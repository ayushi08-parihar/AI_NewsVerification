export function isValidHttpUrl(value: string): boolean {
  try {
    const url = new URL(value);
    return url.protocol === "http:" || url.protocol === "https:";
  } catch {
    return false;
  }
}

export function validateArticleText(title: string, content: string): string | null {
  if (title.trim().length < 5) return "Please enter a descriptive title.";
  if (content.trim().length < 80) return "Article text must contain at least 80 characters.";
  return null;
}
