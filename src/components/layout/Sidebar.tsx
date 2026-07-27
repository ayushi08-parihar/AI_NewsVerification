import Link from "next/link";
import { NAV_ITEMS } from "@/lib/constants";
export function Sidebar(){ return <aside className="glass hidden w-64 rounded-2xl p-3 lg:block"><p className="px-3 pb-2 text-xs font-bold uppercase tracking-wider text-slate-400">Workspace</p>{NAV_ITEMS.map(i=><Link className="block rounded-xl px-3 py-3 font-semibold text-slate-600 hover:bg-blue-50 hover:text-blue-700" key={i.href} href={i.href}>{i.label}</Link>)}</aside> }
