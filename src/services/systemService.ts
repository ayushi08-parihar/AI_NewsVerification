import { apiClient } from "./apiClient";

export interface ApiHealth {
  status: "ok";
  provider: "openai" | "local";
}

export async function getApiHealth(): Promise<ApiHealth> {
  const { data } = await apiClient.get<ApiHealth>("/health", { timeout: 3_000 });
  return data;
}
