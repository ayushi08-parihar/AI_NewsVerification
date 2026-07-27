import type { Evidence } from "./evidence";

export type ClaimVerdict = "Supported" | "Partially supported" | "Contradicted" | "Insufficient evidence";

export interface Claim {
  id: string;
  text: string;
  verdict: ClaimVerdict;
  score: number;
  confidence: number;
  importance: number;
  explanation: string;
  entities: string[];
  evidence: Evidence[];
}
