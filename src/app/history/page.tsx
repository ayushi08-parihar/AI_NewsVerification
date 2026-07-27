"use client";
import { useQuery } from "@tanstack/react-query";
import { getRecentReports } from "@/services/reportService";
import { RecentAnalyses } from "@/components/dashboard/RecentAnalyses";
import { Loader } from "@/components/ui/Loader";
export default function History(){const q=useQuery({queryKey:["history"],queryFn:getRecentReports});return <div className="mx-auto max-w-5xl px-5 py-10"><p className="text-sm font-black uppercase tracking-widest text-blue-600">Saved reports</p><h1 className="mt-2 mb-7 text-4xl font-black">Verification history</h1>{q.isLoading?<Loader/>:q.data?<RecentAnalyses reports={q.data}/>:null}</div>}
