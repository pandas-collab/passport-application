import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface AuthState {
  access_token: string | null;
  token_type: string | null;
  id: number | null;
  username: string | null;

  setAuth: (data: {
    access_token: string;
    token_type: string;
    id: number;
    username: string;
  }) => void;
  clearAuth: () => void;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      access_token: null,
      token_type: null,
      id: null,
      username: null,

      setAuth: (data) =>
        set({
          access_token: data.access_token,
          token_type: data.token_type,
          id: data.id,
          username: data.username,
        }),

      clearAuth: () =>
        set({
          access_token: null,
          token_type: null,
          id: null,
          username: null,
        }),
    }),
    { name: 'auth-store' },
  ),
);
