import { AlertTriangle, CheckCircle2, Info } from "lucide-react";
export function Alert({ children, type = "info" }: { children: React.ReactNode; type?: "info" | "success" | "warning" }) {
  const map = { info: [Info, "border-blue-200 bg-blue-50 text-blue-800"], success: [CheckCircle2, "border-emerald-200 bg-emerald-50 text-emerald-800"], warning: [AlertTriangle, "border-amber-200 bg-amber-50 text-amber-900"] } as const;
  const [Icon, classes] = map[type];
  return <div className={`flex gap-3 rounded-xl border p-4 text-sm ${classes}`}><Icon className="mt-0.5 h-5 w-5 shrink-0" /><div>{children}</div></div>;
}
