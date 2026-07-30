export type EvidenceRelationship = "supporting" | "contradicting" | "neutral";

export interface Evidence {
  id: string;
  source: string;
  title: string;
  passage: string;
  url: string;
  publishedAt?: string;
  relationship: EvidenceRelationship;
  reliabilityScore: number;
  semanticSimilarity: number;
}
