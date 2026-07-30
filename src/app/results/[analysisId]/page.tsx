"use client";
import { use } from "react";
import { AlertTriangle } from "lucide-react";
import { useAnalysisStatus } from "@/hooks/useAnalysisStatus";
import { Loader } from "@/components/ui/Loader";
import { Alert } from "@/components/ui/Alert";
import { CredibilityGauge } from "@/components/analysis/CredibilityGauge";
import { ScoreBreakdown } from "@/components/analysis/ScoreBreakdown";
import { VerificationSummary } from "@/components/analysis/VerificationSummary";
import { ClaimCard } from "@/components/analysis/ClaimCard";
import { AnalysisProgress } from "@/components/analysis/AnalysisProgress";

export default function ResultPage({ params }: { params: Promise<{ analysisId: string }> }) {
  const { analysisId } = use(params);
  const { data, error, isLoading } = useAnalysisStatus(analysisId);

  if (isLoading || (!data && !error)) {
    return <div className="mx-auto max-w-5xl px-5 py-24"><Loader label="Starting analysis..." /></div>;
  }
  if (error || !data) {
    return <div className="mx-auto max-w-3xl px-5 py-16"><Alert type="warning">The report could not be loaded.</Alert></div>;
  }
  if (!("article" in data)) {
    if (data.status === "failed") {
      return <div className="mx-auto max-w-3xl px-5 py-16"><Alert type="warning">{data.error ?? "Analysis failed. Please try again."}</Alert></div>;
    }
    return <div className="mx-auto max-w-3xl px-5 py-16"><AnalysisProgress active={data.status === "processing" ? 2 : 0} /></div>;
  }

  return <div className="mx-auto max-w-7xl px-5 py-10"><div className="mb-8"><p className="text-sm font-bold text-blue-600">Verification report</p><h1 className="mt-2 text-3xl font-black md:text-4xl">{data.article.title}</h1><p className="mt-2 text-slate-500">{data.article.source} · {data.article.topic}</p></div><div className="grid gap-5 lg:grid-cols-[340px_1fr]"><CredibilityGauge {...data.credibility}/><div className="space-y-5"><div className="glass rounded-3xl p-6"><h2 className="text-xl font-black">Executive summary</h2><p className="mt-3 leading-7 text-slate-600">{data.summary}</p><div className="mt-5"><VerificationSummary claims={data.claims}/></div></div><ScoreBreakdown items={data.scoreBreakdown}/></div></div>{data.warnings.length>0&&<div className="mt-6 rounded-2xl border border-amber-200 bg-amber-50 p-5 text-amber-900"><h2 className="flex items-center gap-2 font-black"><AlertTriangle className="h-5 w-5"/>Important warnings</h2><ul className="mt-2 list-disc space-y-1 pl-5 text-sm">{data.warnings.map(w=><li key={w}>{w}</li>)}</ul></div>}<section className="mt-10"><h2 className="mb-5 text-2xl font-black">Claim-by-claim verification</h2><div className="space-y-5">{data.claims.map((c,i)=><ClaimCard claim={c} index={i} key={c.id}/>)}</div></section></div>;
}
