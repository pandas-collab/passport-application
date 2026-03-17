const STORAGE_KEY = 'access_token';

export function storeToken(token: string): void {
  localStorage.setItem(STORAGE_KEY, token);
}

export function getToken(): string | null {
  return localStorage.getItem(STORAGE_KEY);
}

export function clearToken(): void {
  localStorage.removeItem(STORAGE_KEY);
}

export function getAuthorizationHeader(): string {
  const token = getToken();
  return token ? `Bearer ${token}` : '';
}
