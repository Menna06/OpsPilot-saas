import axios from 'axios';

const apiClient = axios.create({
  baseURL: 'http://localhost:8000', // Our local FastAPI backend
  headers: {
    'Content-Type': 'application/json',
  },
});

// Automatic Request Interceptor
// This runs before EVERY request. It pulls the JWT from localStorage and attaches it.
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('opspilot_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Automatic Response Interceptor
// If the server says 401 Unauthorized, automatically log the user out.
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      localStorage.removeItem('opspilot_token');
      // Redirect to login if needed: window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default apiClient;
