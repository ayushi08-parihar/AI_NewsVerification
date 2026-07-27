"use client";
import { useRouter } from "next/navigation";
import { ArticleInput } from "@/components/analysis/ArticleInput";
import { useAnalysis } from "@/hooks/useAnalysis";
import { useAnalysisStore } from "@/store/analysisStore";
import { Alert } from "@/components/ui/Alert";
export default function AnalyzePage(){const router=useRouter();const mutation=useAnalysis();const setId=useAnalysisStore(s=>s.setLatestAnalysisId);return <div className="mx-auto max-w-4xl px-5 py-12"><div className="mb-8 text-center"><p className="text-sm font-black uppercase tracking-[.2em] text-blue-600">News verification</p><h1 className="mt-3 text-4xl font-black">Analyze an article</h1><p className="mx-auto mt-3 max-w-2xl leading-7 text-slate-600">Submit a public article URL or paste its text. The platform will identify claims and build an evidence-based report.</p></div>{mutation.isError&&<div className="mb-4"><Alert type="warning">Analysis could not start. Check the API configuration and try again.</Alert></div>}<ArticleInput loading={mutation.isPending} onSubmit={input=>mutation.mutate(input,{onSuccess:job=>{setId(job.analysisId);router.push(`/results/${job.analysisId}`)}})}/><div className="mt-5"><Alert>Demo mode is enabled by default. Set <code>NEXT_PUBLIC_USE_MOCK_API=false</code> after your FastAPI endpoints are ready.</Alert></div></div>}
