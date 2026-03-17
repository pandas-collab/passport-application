const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function registerUser(data: { username: string; email: string; password: string }) {
  return fetch(`${API_BASE_URL}/api/register`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(data),
  });
}

export async function loginUser(data: { identifier: string; password: string }) {
  return fetch(`${API_BASE_URL}/api/login`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(data),
  });
}
