export interface LoginRequest {
  identifier: string; // username OR e-mail
  password: string;
}

export interface LoginResponse {
  access_token: string;
  token_type: 'bearer';
  id: number;
  username: string;
}
