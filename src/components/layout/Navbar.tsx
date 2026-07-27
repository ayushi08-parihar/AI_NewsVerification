"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Menu, ShieldCheck, X } from "lucide-react";
import { useState } from "react";
import { NAV_ITEMS } from "@/lib/constants";
import { Button } from "@/components/ui/Button";

export function Navbar() {
  const path = usePathname();
  const [open, setOpen] = useState(false);
  return <header className="sticky top-0 z-50 border-b border-blue-100/80 bg-white/85 backdrop-blur-xl">
    <div className="mx-auto flex max-w-7xl items-center justify-between px-5 py-4">
      <Link href="/" className="flex items-center gap-2 font-black text-slate-900"><span className="rounded-xl bg-blue-600 p-2 text-white"><ShieldCheck className="h-5 w-5" /></span><span>VeriNews <span className="text-blue-600">AI</span></span></Link>
      <nav className="hidden items-center gap-1 md:flex">{NAV_ITEMS.map(item => <Link key={item.href} href={item.href} className={`rounded-lg px-3 py-2 text-sm font-semibold ${path===item.href ? "bg-blue-50 text-blue-700" : "text-slate-600 hover:bg-slate-50"}`}>{item.label}</Link>)}</nav>
      <div className="hidden gap-2 md:flex"><Link href="/login"><Button variant="ghost">Log in</Button></Link><Link href="/analyze"><Button>Verify news</Button></Link></div>
      <button className="md:hidden" onClick={() => setOpen(v=>!v)} aria-label="Toggle menu">{open?<X/>:<Menu/>}</button>
    </div>
    {open && <div className="border-t bg-white p-4 md:hidden">{NAV_ITEMS.map(item => <Link onClick={()=>setOpen(false)} key={item.href} href={item.href} className="block rounded-lg px-3 py-3 font-semibold text-slate-700 hover:bg-blue-50">{item.label}</Link>)}</div>}
  </header>;
}
