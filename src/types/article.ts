export interface ArticleInput {
  title?: string;
  content?: string;
  url?: string;
}

export interface Article {
  id: string;
  title: string;
  source: string;
  author?: string;
  publishedAt?: string;
  url?: string;
  excerpt?: string;
  topic?: string;
}
