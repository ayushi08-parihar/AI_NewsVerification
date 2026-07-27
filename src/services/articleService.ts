import type { ArticleInput } from "@/types/article";
import type { AnalysisJob } from "@/types/report";
import { apiClient } from "./apiClient";
import { USE_MOCK_API } from "@/lib/constants";

export async function analyzeArticle(input: ArticleInput): Promise<AnalysisJob> {
  if (USE_MOCK_API) {
    await new Promise((resolve) => setTimeout(resolve, 850));
    return { analysisId: "demo-analysis-001", status: "completed" };
  }
  const endpoint = input.url ? "/articles/analyze-url" : "/articles/analyze-text";
  const { data } = await apiClient.post<AnalysisJob>(endpoint, input);
  return data;
}
