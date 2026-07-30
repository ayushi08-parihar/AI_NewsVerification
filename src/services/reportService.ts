import type { AnalysisJob, VerificationReport } from "@/types/report";
import { apiClient } from "./apiClient";
import { demoReport } from "./mockData";
import { USE_MOCK_API } from "@/lib/constants";

export async function getReport(analysisId: string): Promise<VerificationReport | AnalysisJob> {
  if (USE_MOCK_API) {
    await new Promise((resolve) => setTimeout(resolve, 400));
    return { ...demoReport, analysisId };
  }
  const { data } = await apiClient.get<VerificationReport | AnalysisJob>(`/analyses/${analysisId}`);
  return data;
}

export async function getRecentReports(): Promise<VerificationReport[]> {
  if (USE_MOCK_API) return [demoReport, { ...demoReport, analysisId: "demo-002", credibility: { score: 43, label: "Poorly supported", confidence: "High" }, article: { ...demoReport.article, id: "article-002", title: "Viral post claims immediate nationwide policy change", topic: "Politics" } }];
  const { data } = await apiClient.get<VerificationReport[]>("/reports/recent");
  return data;
}
