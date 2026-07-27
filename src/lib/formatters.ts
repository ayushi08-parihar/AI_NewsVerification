export function formatDate(value?: string): string {
  if (!value) return "Unknown date";
  return new Intl.DateTimeFormat("en-IN", { dateStyle: "medium", timeStyle: "short" }).format(new Date(value));
}

export function scoreLabel(score: number): string {
  if (score >= 85) return "Highly supported";
  if (score >= 70) return "Mostly supported";
  if (score >= 50) return "Mixed or uncertain";
  if (score >= 30) return "Poorly supported";
  return "Strongly contradicted";
}
