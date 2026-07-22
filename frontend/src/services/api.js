import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('safeshield_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// API helper functions
export const fetchDashboard = () => api.get('/dashboard').then(r => r.data);
export const fetchSensors = (zone, type) => api.get('/sensors', { params: { zone, sensor_type: type } }).then(r => r.data);
export const fetchRisk = () => api.get('/risk').then(r => r.data);
export const fetchWorkers = () => api.get('/workers').then(r => r.data);
export const fetchAlerts = (severity, limit = 20) => api.get('/alerts', { params: { severity, limit } }).then(r => r.data);
export const fetchIncidents = () => api.get('/incidents').then(r => r.data);
export const fetchCompliance = () => api.get('/compliance').then(r => r.data);
export const fetchMaintenance = () => api.get('/maintenance').then(r => r.data);
export const fetchReport = (type) => api.get('/report', { params: { report_type: type } }).then(r => r.data);
export const fetchDigitalTwin = () => api.get('/digital-twin').then(r => r.data);
export const fetchAgents = () => api.get('/agents').then(r => r.data);
export const fetchAnalytics = () => api.get('/analytics').then(r => r.data);

export default api;
