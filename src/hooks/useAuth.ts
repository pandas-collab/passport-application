import { useState } from "react";
import { login, LoginPayload } from "../services/api/auth";

export function useAuth() {
  const [loading, setLoading] = useState(false);

  async function performLogin(payload: LoginPayload, onSuccess?: () => void): Promise<void> {
    setLoading(true);
    try {
      const result = await login(payload);
      localStorage.setItem("token", result.access_token);
      onSuccess?.();
    } finally {
      setLoading(false);
    }
  }

  return { login: performLogin, loading };
}
