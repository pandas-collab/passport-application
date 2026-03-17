import type { LoginRequest, LoginResponse } from '@/lib/types/auth';

const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function login(payload: LoginRequest): Promise<LoginResponse> {
  const res = await fetch(`${apiUrl}/api/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const err: any = await res.json();
    throw new Error(err.detail || 'Login failed');
  }
  return res.json();
}
