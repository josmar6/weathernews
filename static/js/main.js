    const form = document.getElementById('mainForm');
    const cityInput = document.getElementById('cityInput');
    const topicInput = document.getElementById('topicInput');
    const cityErrorMsg = document.getElementById('cityErrorMsg');
    const topicErrorMsg = document.getElementById('topicErrorMsg');
    const searchBtn = document.getElementById('searchBtn');
    const loadingSpinner = document.getElementById('loadingSpinner');
    const btnText = document.querySelector('.btn-text');
    
    function removeErrorHighlight(inputElement, errorElement) {
        if (inputElement.classList.contains('input-error-highlight')) {
            inputElement.classList.remove('input-error-highlight');
        }
        if (errorElement) {
            errorElement.style.display = 'none';
        }
        inputElement.style.border = '';
        inputElement.style.backgroundColor = '';
    }
    
    function showErrorHighlight(inputElement, errorElement) {
        inputElement.classList.add('input-error-highlight');
        if (errorElement) {
            errorElement.style.display = 'flex';
        }
        inputElement.style.border = '2px solid #dc3545';
        inputElement.style.backgroundColor = '#fff8f8';
    }
    
    cityInput.addEventListener('input', function() {
        if (cityInput.value.trim() !== '') removeErrorHighlight(cityInput, cityErrorMsg);
    });
    topicInput.addEventListener('input', function() {
        if (topicInput.value.trim() !== '') removeErrorHighlight(topicInput, topicErrorMsg);
    });
    
    form.addEventListener('submit', function(event) {
        let isValid = true;
        const cityVal = cityInput.value.trim();
        const topicVal = topicInput.value.trim();
        
        removeErrorHighlight(cityInput, cityErrorMsg);
        removeErrorHighlight(topicInput, topicErrorMsg);
        
        if (cityVal === "") {
            showErrorHighlight(cityInput, cityErrorMsg);
            isValid = false;
        }
        if (topicVal === "") {
            showErrorHighlight(topicInput, topicErrorMsg);
            isValid = false;
        }
        
        if (!isValid) {
            event.preventDefault();
            document.querySelector('.search-card').scrollIntoView({ behavior: 'smooth', block: 'start' });
            return false;
        }
        
        searchBtn.disabled = true;
        loadingSpinner.classList.remove('d-none');
        btnText.innerHTML = `<i class="bi bi-hourglass-split"></i> Loading...`;
        return true;
    });
    
    document.addEventListener('DOMContentLoaded', function() {
        removeErrorHighlight(cityInput, cityErrorMsg);
        removeErrorHighlight(topicInput, topicErrorMsg);
        cityErrorMsg.style.display = 'none';
        topicErrorMsg.style.display = 'none';
        cityInput.setAttribute('required', 'required');
        topicInput.setAttribute('required', 'required');
    });
    form.setAttribute('novalidate', 'true');
    
    cityInput.addEventListener('paste', function() {
        setTimeout(() => { if (cityInput.value.trim() !== '') removeErrorHighlight(cityInput, cityErrorMsg); }, 10);
    });
    topicInput.addEventListener('paste', function() {
        setTimeout(() => { if (topicInput.value.trim() !== '') removeErrorHighlight(topicInput, topicErrorMsg); }, 10);
    });
    
    cityInput.addEventListener('focus', function() {
        if (cityInput.classList.contains('input-error-highlight') && cityInput.value.trim() !== '') removeErrorHighlight(cityInput, cityErrorMsg);
    });
    topicInput.addEventListener('focus', function() {
        if (topicInput.classList.contains('input-error-highlight') && topicInput.value.trim() !== '') removeErrorHighlight(topicInput, topicErrorMsg);
    });