"use client";
import dynamic from "next/dynamic";
import { useQuery } from "@tanstack/react-query";
import { getDashboardStatistics } from "@/services/dashboardService";
import { getRecentReports } from "@/services/reportService";
import { Loader } from "@/components/ui/Loader";
import { Alert } from "@/components/ui/Alert";
import { StatisticsCards } from "@/components/dashboard/StatisticsCards";
import { RecentAnalyses } from "@/components/dashboard/RecentAnalyses";
import { TrendingClaims } from "@/components/dashboard/TrendingClaims";

const chartFallback = () => (
  <div className="glass flex h-96 items-center justify-center rounded-3xl p-5">
    <Loader label="Loading chart..." />
  </div>
);

const CredibilityChart = dynamic(
  () => import("@/components/dashboard/CredibilityChart").then((module) => module.CredibilityChart),
  { ssr: false, loading: chartFallback },
);
const TopicChart = dynamic(
  () => import("@/components/dashboard/TopicChart").then((module) => module.TopicChart),
  { ssr: false, loading: chartFallback },
);

export default function Dashboard() {
  const stats = useQuery({
    queryKey: ["dashboard"],
    queryFn: getDashboardStatistics,
    retry: false,
  });
  const reports = useQuery({
    queryKey: ["reports", "recent"],
    queryFn: getRecentReports,
    retry: false,
  });

  if (stats.isLoading || reports.isLoading) {
    return <div className="mx-auto max-w-7xl px-5 py-20"><Loader label="Loading dashboard..." /></div>;
  }

  if (stats.isError || reports.isError || !stats.data || !reports.data) {
    return (
      <div className="mx-auto max-w-3xl px-5 py-20">
        <Alert type="warning">The dashboard API is unavailable. Start the backend on port 8000 and try again.</Alert>
      </div>
    );
  }

  return <div className="mx-auto max-w-7xl px-5 py-10"><div className="mb-7"><p className="text-sm font-black uppercase tracking-widest text-blue-600">Analytics</p><h1 className="mt-2 text-4xl font-black">Verification dashboard</h1></div><StatisticsCards data={stats.data}/><div className="mt-5 grid gap-5 xl:grid-cols-[1.6fr_1fr]"><CredibilityChart data={stats.data.credibilityDistribution}/><TopicChart data={stats.data.topicDistribution}/></div><div className="mt-5 grid gap-5 xl:grid-cols-[1.6fr_1fr]"><RecentAnalyses reports={reports.data}/><TrendingClaims/></div></div>;
}
