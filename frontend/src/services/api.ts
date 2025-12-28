import axios from 'axios';

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000',
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface Product {
  id: string;
  name: string;
  price: number;
  is_sponsored: boolean;
  stock: number;
  description?: string;
}

export interface ChatResponse {
  response: string;
  thought_process?: string;
}

export interface OptimizeResponse {
  optimized_description: string;
}

export const endpoints = {
  getProducts: () => api.get<Product[]>('/products'),
  chat: (user_query: string) => api.post<ChatResponse>('/chat', { user_query }),
  optimize: (description: string) => api.post<OptimizeResponse>('/optimize', { description }),
  getAudit: () => api.post('/audit'), // Using POST as defined in backend
};

export default api;
