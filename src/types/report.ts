import type { Article } from "./article";
import type { Claim } from "./claim";

export type AnalysisStatus = "pending" | "processing" | "completed" | "failed";

export interface ScoreBreakdownItem {
  label: string;
  score: number;
  weight: number;
}

export interface VerificationReport {
  analysisId: string;
  status: AnalysisStatus;
  createdAt: string;
  article: Article;
  credibility: {
    score: number;
    label: string;
    confidence: "Low" | "Medium" | "High";
  };
  summary: string;
  warnings: string[];
  scoreBreakdown: ScoreBreakdownItem[];
  claims: Claim[];
}

export interface AnalysisJob {
  analysisId: string;
  status: AnalysisStatus;
  error?: string | null;
}
