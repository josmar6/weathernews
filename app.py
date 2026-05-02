from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Replace these with your real API keys
WEATHER_API_KEY = "0f5a04ea7381cd03a30072f798d72568"
NEWS_API_KEY = "f34064282fe0495f8affb0e25510daa3"


@app.route('/', methods=['GET', 'POST'])
def home():
    # Default values
    city = "Tacloban"
    topic = "Technology"

    weather = None
    news_list = []
    error = None
    weather_error = None
    news_error = None

    # If form is submitted
    if request.method == 'POST':
        city = request.form.get('city', '').strip()
        topic = request.form.get('topic', '').strip()

        # Validate inputs
        if not city:
            weather_error = "Please enter a city name to check the weather."
        if not topic:
            news_error = "Please enter a topic to find news articles."

    # -----------------------------
    # WEATHER API - Only fetch if city is provided
    # -----------------------------
    if city and not weather_error:
        weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"

        try:
            weather_response = requests.get(weather_url, timeout=10)
            weather_data = weather_response.json()

            if weather_data.get("cod") == 200:
                weather = {
                    "city": weather_data["name"],
                    "country": weather_data["sys"]["country"],
                    "temperature": round(weather_data["main"]["temp"], 1),
                    "condition": weather_data["weather"][0]["description"].capitalize(),
                    "humidity": weather_data["main"]["humidity"],
                    "wind_speed": round(weather_data["wind"]["speed"], 1),
                    "feels_like": round(weather_data["main"]["feels_like"], 1)
                }
            elif weather_data.get("cod") == "404":
                weather_error = f"Couldn't find '{city}'. Try another city name (e.g., London, Tokyo, Manila)."
            elif weather_data.get("cod") == "401":
                weather_error = "Weather service is temporarily unavailable. Please try again later."
            else:
                weather_error = f"Weather lookup failed. Please check the city name and try again."
        except requests.exceptions.Timeout:
            weather_error = "Weather service is taking too long. Please check your internet connection."
        except requests.exceptions.ConnectionError:
            weather_error = "Network error. Please check your internet connection and try again."
        except Exception as e:
            weather_error = "Unable to fetch weather data. Please try again in a moment."

    # -----------------------------
    # NEWS API - Only fetch if topic is provided
    # -----------------------------
    if topic and not news_error:
        news_url = f"https://newsapi.org/v2/everything?q={topic}&pageSize=5&apiKey={NEWS_API_KEY}"

        try:
            news_response = requests.get(news_url, timeout=10)
            news_data = news_response.json()

            if news_data.get("status") == "ok":
                articles = news_data.get("articles", [])
                if articles:
                    for article in articles[:5]:
                        # Clean up description
                        description = article.get("description")
                        if not description or description == "[Removed]" or len(description.strip()) < 10:
                            description = f"Read this article about {topic} to learn more."
                        
                        news_list.append({
                            "title": article.get("title", f"News about {topic}"),
                            "description": description,
                            "url": article.get("url", "#")
                        })
                else:
                    news_error = f"No news found for '{topic}'. Try a different topic like 'climate', 'sports', or 'business'."
            elif news_data.get("status") == "error":
                if news_data.get("code") == "apiKeyInvalid":
                    news_error = "🔑 News API key is invalid. Please check your configuration."
                elif news_data.get("code") == "rateLimited":
                    news_error = "Too many requests. Please wait a moment before searching again."
                else:
                    news_error = f"News service error: {news_data.get('message', 'Please try again')}"
            else:
                news_error = "Unable to fetch news at this moment. Please try again later."
        except requests.exceptions.Timeout:
            news_error = "News service is taking too long. Please check your connection."
        except requests.exceptions.ConnectionError:
            news_error = "Network error. Please check your internet connection."
        except Exception as e:
            news_error = "Unable to fetch news. Please try again in a moment."

    return render_template(
        'index.html',
        weather=weather,
        news_list=news_list,
        city=city,
        topic=topic,
        error=error,
        weather_error=weather_error,
        news_error=news_error
    )


if __name__ == '__main__':
    app.run(debug=True)