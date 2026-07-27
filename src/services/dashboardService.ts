import type { DashboardStatistics } from "@/types/api";
import { apiClient } from "./apiClient";
import { dashboardStatistics } from "./mockData";
import { USE_MOCK_API } from "@/lib/constants";

export async function getDashboardStatistics(): Promise<DashboardStatistics> {
  if (USE_MOCK_API) return dashboardStatistics;
  const { data } = await apiClient.get<DashboardStatistics>("/dashboard/statistics");
  return data;
}
