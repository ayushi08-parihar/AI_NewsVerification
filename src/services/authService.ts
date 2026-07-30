import { apiClient } from "./apiClient";

export interface LoginPayload { email: string; password: string }
export interface RegisterPayload extends LoginPayload { name: string }
export interface AuthResponse { accessToken: string; user: { id: string; name: string; email: string } }

export async function login(payload: LoginPayload): Promise<AuthResponse> {
  const { data } = await apiClient.post<AuthResponse>("/auth/login", payload);
  return data;
}

export async function register(payload: RegisterPayload): Promise<AuthResponse> {
  const { data } = await apiClient.post<AuthResponse>("/auth/register", payload);
  return data;
}
