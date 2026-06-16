const API_BASE_URL = 'http://127.0.0.1:8000/api';

// Simple toast alert notification helper
function showToast(message, type = 'primary') {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'toast-container';
        document.body.appendChild(container);
    }
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    
    // Set colors based on toast type
    if (type === 'success') toast.style.borderLeftColor = 'var(--secondary)';
    else if (type === 'danger') toast.style.borderLeftColor = 'var(--danger)';
    else if (type === 'warning') toast.style.borderLeftColor = 'var(--warning)';
    else toast.style.borderLeftColor = 'var(--primary)';

    toast.innerHTML = `
        <span style="font-weight: 500; font-size: 14px;">${message}</span>
        <button style="background:none; border:none; color:var(--text-secondary); cursor:pointer; font-size: 14px; font-weight:bold; margin-left:16px;" onclick="this.parentElement.remove()">✕</button>
    `;
    container.appendChild(toast);
    
    // Automatically fade out and remove after 4 seconds
    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(10px)';
        toast.style.transition = 'all 0.4s ease';
        setTimeout(() => toast.remove(), 400);
    }, 4000);
}

// Fetch wrapper with automatic JWT injection and token refresh interceptor
async function apiRequest(endpoint, options = {}) {
    // Standardize URL structure
    let cleanEndpoint = endpoint.replace(/^\//, '');
    const url = endpoint.startsWith('http') ? endpoint : `${API_BASE_URL}/${cleanEndpoint}`;
    
    // Setup default headers
    options.headers = options.headers || {};
    if (!(options.body instanceof FormData)) {
        options.headers['Content-Type'] = options.headers['Content-Type'] || 'application/json';
    }
    
    // Inject bearer authorization token if it exists in local storage
    const token = localStorage.getItem('access_token');
    if (token) {
        options.headers['Authorization'] = `Bearer ${token}`;
    }

    try {
        let response = await fetch(url, options);

        // Handle expired token (401 Unauthorized status code)
        if (response.status === 401 && localStorage.getItem('refresh_token')) {
            console.log('Access token expired. Attempting token refresh...');
            const refreshed = await refreshAccessToken();
            if (refreshed) {
                // Retry original request with the fresh token
                options.headers['Authorization'] = `Bearer ${localStorage.getItem('access_token')}`;
                response = await fetch(url, options);
            } else {
                // Wipe credentials and redirect to login if refresh fails
                logoutUser();
                throw new Error('Session expired. Please log in again.');
            }
        }

        // Parse JSON output if present
        const contentType = response.headers.get('content-type');
        let data = null;
        if (contentType && contentType.includes('application/json')) {
            data = await response.json();
        }

        if (!response.ok) {
            // Retrieve django error detail if provided
            let errorMsg = 'An error occurred';
            if (data) {
                if (data.detail) errorMsg = data.detail;
                else if (data.message) errorMsg = data.message;
                else if (typeof data === 'object') {
                    // Extract fields errors (like validation errors: {username: ["already exists"]})
                    errorMsg = Object.entries(data)
                        .map(([field, errors]) => `${field}: ${Array.isArray(errors) ? errors.join(', ') : errors}`)
                        .join('\n');
                }
            }
            throw { status: response.status, message: errorMsg, data: data };
        }

        return data;
    } catch (err) {
        console.error(`API Request Error on ${url}:`, err);
        throw err;
    }
}

// SimpleJWT Token refresh function
async function refreshAccessToken() {
    const refresh = localStorage.getItem('refresh_token');
    if (!refresh) return false;

    try {
        const response = await fetch(`${API_BASE_URL}/accounts/token/refresh/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ refresh: refresh })
        });
        if (response.ok) {
            const data = await response.json();
            localStorage.setItem('access_token', data.access);
            return true;
        }
    } catch (err) {
        console.error('API token refresh error:', err);
    }
    return false;
}

function logoutUser() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user_info');
    showToast('Logged out successfully.', 'warning');
    setTimeout(() => {
        window.location.href = 'login.html';
    }, 800);
}

function getUserInfo() {
    const userStr = localStorage.getItem('user_info');
    try {
        return userStr ? JSON.parse(userStr) : null;
    } catch (e) {
        return null;
    }
}
