import axios, { AxiosError } from 'axios';
import type { ApiError } from './api.types';

const API_BASE = import.meta.env.VITE_API_BASE || 'https://api.passport.local';

export const api = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

export async function apiPost<T>(path: string, body: unknown): Promise<T> {
  try {
    const { data } = await api.post<T>(path, body);
    return data;
  } catch (err) {
    const axiosError = err as AxiosError<ApiError>;
    throw new Error(axiosError.response?.data?.detail ?? 'Network error');
  }
}
