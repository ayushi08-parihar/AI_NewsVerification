"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/Button";
import { Alert } from "@/components/ui/Alert";
import { login } from "@/services/authService";
import { useAuthStore } from "@/store/authStore";

export default function Login() {
  const router = useRouter();
  const setAuth = useAuthStore((state) => state.setAuth);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  async function submit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault(); setLoading(true); setError(null);
    const form = new FormData(event.currentTarget);
    try {
      const result = await login({ email: String(form.get("email")), password: String(form.get("password")) });
      setAuth(result.user, result.accessToken); router.push("/dashboard");
    } catch { setError("Login failed. Check your email and password."); } finally { setLoading(false); }
  }
  return <div className="mx-auto max-w-md px-5 py-16"><div className="glass rounded-3xl p-7"><h1 className="text-3xl font-black">Welcome back</h1><p className="mt-2 text-sm text-slate-500">Access your saved verification workspace.</p>{error&&<div className="mt-4"><Alert type="warning">{error}</Alert></div>}<form onSubmit={submit} className="mt-6 space-y-4"><input required name="email" type="email" placeholder="Email address" className="w-full rounded-xl border border-blue-100 px-4 py-3 outline-none focus:border-blue-500"/><input required minLength={8} name="password" type="password" placeholder="Password" className="w-full rounded-xl border border-blue-100 px-4 py-3 outline-none focus:border-blue-500"/><Button disabled={loading} className="w-full" type="submit">{loading ? "Logging in..." : "Log in"}</Button></form></div></div>;
}
