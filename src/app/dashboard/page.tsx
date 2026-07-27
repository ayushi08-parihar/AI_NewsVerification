"use client";
import { useQuery } from "@tanstack/react-query";
import { getDashboardStatistics } from "@/services/dashboardService";
import { getRecentReports } from "@/services/reportService";
import { Loader } from "@/components/ui/Loader";
import { StatisticsCards } from "@/components/dashboard/StatisticsCards";
import { CredibilityChart } from "@/components/dashboard/CredibilityChart";
import { TopicChart } from "@/components/dashboard/TopicChart";
import { RecentAnalyses } from "@/components/dashboard/RecentAnalyses";
import { TrendingClaims } from "@/components/dashboard/TrendingClaims";
export default function Dashboard(){const stats=useQuery({queryKey:["dashboard"],queryFn:getDashboardStatistics});const reports=useQuery({queryKey:["reports","recent"],queryFn:getRecentReports});if(stats.isLoading||reports.isLoading)return <div className="mx-auto max-w-7xl px-5 py-20"><Loader label="Loading dashboard..."/></div>;if(!stats.data||!reports.data)return null;return <div className="mx-auto max-w-7xl px-5 py-10"><div className="mb-7"><p className="text-sm font-black uppercase tracking-widest text-blue-600">Analytics</p><h1 className="mt-2 text-4xl font-black">Verification dashboard</h1></div><StatisticsCards data={stats.data}/><div className="mt-5 grid gap-5 xl:grid-cols-[1.6fr_1fr]"><CredibilityChart data={stats.data.credibilityDistribution}/><TopicChart data={stats.data.topicDistribution}/></div><div className="mt-5 grid gap-5 xl:grid-cols-[1.6fr_1fr]"><RecentAnalyses reports={reports.data}/><TrendingClaims/></div></div>}
