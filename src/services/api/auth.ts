import axios from "axios";

export interface LoginPayload {
  identifier: string;
  password: string;
}

export interface LoginResult {
  access_token: string;
  token_type: string;
  user: { id: number; username: string };
}

export async function login(payload: LoginPayload): Promise<LoginResult> {
  const { data } = await axios.post("/api/login", payload);
  return {
    access_token: data.access_token,
    token_type: data.token_type,
    user: { id: data.id, username: data.username },
  };
}
