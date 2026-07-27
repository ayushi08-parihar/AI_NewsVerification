export interface ApiErrorResponse {
  detail?: string;
  message?: string;
}

export interface DashboardStatistics {
  totalAnalyses: number;
  supportedClaims: number;
  contradictedClaims: number;
  uncertainClaims: number;
  averageCredibility: number;
  credibilityDistribution: { name: string; value: number }[];
  topicDistribution: { name: string; value: number }[];
}
