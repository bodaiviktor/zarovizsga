import axios from 'axios';
const API = axios.create({ baseURL: import.meta.env.VITE_API_BASE || 'http://localhost:4000/api' });
export const setToken = (token) => { API.defaults.headers.common['Authorization'] = `Bearer ${token}`; };
export default API;
