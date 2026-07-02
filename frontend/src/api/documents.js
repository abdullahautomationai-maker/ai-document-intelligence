import axios from 'axios';

const API_BASE = 'http://localhost:8000';

export const uploadDocument = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  const response = await axios.post(`${API_BASE}/documents/upload`, formData);
  return response.data;
};

export const listDocuments = async (search = '') => {
  const response = await axios.get(`${API_BASE}/documents/`, {
    params: search ? { search } : {}
  });
  return response.data;
};

export const getDocument = async (id) => {
  const response = await axios.get(`${API_BASE}/documents/${id}`);
  return response.data;
};

export const deleteDocument = async (id) => {
  const response = await axios.delete(`${API_BASE}/documents/${id}`);
  return response.data;
};

export const askQuestion = async (id, question) => {
  const response = await axios.post(`${API_BASE}/documents/${id}/ask`, { question });
  return response.data;
};