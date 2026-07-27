import type { VerificationReport } from "@/types/report";
import type { DashboardStatistics } from "@/types/api";

export const demoReport: VerificationReport = {
  analysisId: "demo-analysis-001",
  status: "completed",
  createdAt: "2026-07-16T13:15:00Z",
  article: {
    id: "article-001",
    title: "National clean-energy programme will begin next year",
    source: "Submitted article",
    author: "Demo Author",
    publishedAt: "2026-07-15T08:30:00Z",
    topic: "Environment",
    excerpt: "The article discusses a proposed clean-energy programme and its expected implementation timeline.",
  },
  credibility: { score: 72, label: "Mostly supported", confidence: "Medium" },
  summary: "Two central claims are supported by official announcements. One numerical claim is only partially supported, and the implementation date remains uncertain.",
  warnings: ["One statistic is not linked to a primary dataset.", "The headline expresses more certainty than the available evidence."],
  scoreBreakdown: [
    { label: "Evidence support", score: 78, weight: 35 },
    { label: "Source reliability", score: 70, weight: 20 },
    { label: "Claim consistency", score: 66, weight: 15 },
    { label: "Evidence quality", score: 76, weight: 10 },
    { label: "Citation transparency", score: 58, weight: 10 },
    { label: "Content quality", score: 82, weight: 5 },
    { label: "Recency relevance", score: 88, weight: 5 },
  ],
  claims: [
    {
      id: "claim-1",
      text: "The government announced a national clean-energy programme.",
      verdict: "Supported",
      score: 91,
      confidence: 0.94,
      importance: 0.95,
      explanation: "An official ministry release confirms that the programme was announced.",
      entities: ["Government", "clean-energy programme"],
      evidence: [
        { id: "ev-1", source: "Ministry of Energy", title: "Official programme announcement", passage: "The ministry announced a national clean-energy transition programme focused on public infrastructure.", url: "https://example.gov/energy-announcement", publishedAt: "2026-07-14T06:00:00Z", relationship: "supporting", reliabilityScore: 97, semanticSimilarity: 0.93 },
        { id: "ev-2", source: "National News Service", title: "Government outlines energy programme", passage: "Officials presented the new programme during a press briefing on Monday.", url: "https://example.com/news-service", publishedAt: "2026-07-14T10:00:00Z", relationship: "supporting", reliabilityScore: 87, semanticSimilarity: 0.88 },
      ],
    },
    {
      id: "claim-2",
      text: "The programme will reduce national emissions by 40 percent within one year.",
      verdict: "Partially supported",
      score: 57,
      confidence: 0.72,
      importance: 0.88,
      explanation: "Official documents describe a 40 percent long-term target, but they do not support the one-year timeline.",
      entities: ["40 percent", "one year"],
      evidence: [
        { id: "ev-3", source: "National Climate Office", title: "Emissions pathway report", passage: "The national pathway targets a 40 percent reduction by 2035 relative to the baseline year.", url: "https://example.gov/climate-pathway", publishedAt: "2026-06-21T06:00:00Z", relationship: "contradicting", reliabilityScore: 96, semanticSimilarity: 0.91 },
        { id: "ev-4", source: "Energy Research Institute", title: "Programme impact assessment", passage: "The programme may contribute to gradual reductions, although first-year impact is expected to be limited.", url: "https://example.edu/impact", publishedAt: "2026-07-01T06:00:00Z", relationship: "supporting", reliabilityScore: 91, semanticSimilarity: 0.84 },
      ],
    },
    {
      id: "claim-3",
      text: "Implementation will begin in January 2027.",
      verdict: "Insufficient evidence",
      score: 48,
      confidence: 0.58,
      importance: 0.74,
      explanation: "The announcement says implementation will begin next year, but no official source confirms January.",
      entities: ["January 2027"],
      evidence: [
        { id: "ev-5", source: "Ministry of Energy", title: "Implementation overview", passage: "Initial implementation is expected to begin during 2027, subject to budget approval.", url: "https://example.gov/implementation", publishedAt: "2026-07-14T06:00:00Z", relationship: "neutral", reliabilityScore: 97, semanticSimilarity: 0.86 },
      ],
    },
  ],
};

export const dashboardStatistics: DashboardStatistics = {
  totalAnalyses: 1248,
  supportedClaims: 2314,
  contradictedClaims: 604,
  uncertainClaims: 911,
  averageCredibility: 68,
  credibilityDistribution: [
    { name: "Highly supported", value: 242 },
    { name: "Mostly supported", value: 384 },
    { name: "Mixed", value: 351 },
    { name: "Poorly supported", value: 178 },
    { name: "Contradicted", value: 93 },
  ],
  topicDistribution: [
    { name: "Politics", value: 31 },
    { name: "Health", value: 22 },
    { name: "Technology", value: 18 },
    { name: "Environment", value: 16 },
    { name: "Economy", value: 13 },
  ],
};
