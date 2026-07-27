import { create } from "zustand";

interface AnalysisState {
  latestAnalysisId: string | null;
  setLatestAnalysisId: (id: string) => void;
}

export const useAnalysisStore = create<AnalysisState>((set) => ({
  latestAnalysisId: null,
  setLatestAnalysisId: (id) => set({ latestAnalysisId: id }),
}));
