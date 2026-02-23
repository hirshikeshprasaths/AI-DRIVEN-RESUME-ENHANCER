import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const resumeAPI = {
  upload: (formData) => {
    return api.post('/resume/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },
  
  getResume: (id) => api.get(`/resume/${id}`),
  
  deleteResume: (id) => api.delete(`/resume/${id}`),
  
  listResumes: () => api.get('/resume/list'),
};

export const analysisAPI = {
  analyze: (resumeId) => api.post(`/analysis/${resumeId}`),
  
  getAnalysis: (resumeId) => api.get(`/analysis/${resumeId}`),
};

export const enhancementAPI = {
  generate: (resumeId) => api.post(`/enhancement/${resumeId}`),
  
  getEnhancements: (resumeId) => api.get(`/enhancement/${resumeId}`),
};

export default api;