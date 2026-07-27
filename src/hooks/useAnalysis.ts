"use client";
import { useMutation } from "@tanstack/react-query";
import { analyzeArticle } from "@/services/articleService";

export function useAnalysis() {
  return useMutation({ mutationFn: analyzeArticle });
}
