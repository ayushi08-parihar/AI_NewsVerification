import type { Claim } from "@/types/claim";
import { apiClient } from "./apiClient";
import { demoReport } from "./mockData";
import { USE_MOCK_API } from "@/lib/constants";

export async function verifyClaim(claim: string): Promise<Claim> {
  if (USE_MOCK_API) return { ...demoReport.claims[0], text: claim };
  const { data } = await apiClient.post<Claim>("/claims/verify", { claim });
  return data;
}
