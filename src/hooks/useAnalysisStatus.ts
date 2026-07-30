"use client";
import { useQuery } from "@tanstack/react-query";
import { getReport } from "@/services/reportService";

export function useAnalysisStatus(analysisId: string) {
  return useQuery({
    queryKey: ["analysis", analysisId],
    queryFn: () => getReport(analysisId),
    enabled: Boolean(analysisId),
    refetchInterval: (query) => {
      const result = query.state.data;
      if (!result || !("article" in result)) {
        return result?.status === "failed" ? false : 1_000;
      }
      return false;
    },
  });
}
