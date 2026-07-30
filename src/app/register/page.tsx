"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/Button";
import { Alert } from "@/components/ui/Alert";
import { register } from "@/services/authService";
import { useAuthStore } from "@/store/authStore";

export default function Register() {
  const router = useRouter();
  const setAuth = useAuthStore((state) => state.setAuth);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  async function submit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault(); setLoading(true); setError(null);
    const form = new FormData(event.currentTarget);
    try {
      const result = await register({ name: String(form.get("name")), email: String(form.get("email")), password: String(form.get("password")) });
      setAuth(result.user, result.accessToken); router.push("/dashboard");
    } catch { setError("Registration failed. The email may already be registered."); } finally { setLoading(false); }
  }
  return <div className="mx-auto max-w-md px-5 py-16"><div className="glass rounded-3xl p-7"><h1 className="text-3xl font-black">Create account</h1>{error&&<div className="mt-4"><Alert type="warning">{error}</Alert></div>}<form onSubmit={submit} className="mt-6 space-y-4"><input required name="name" minLength={2} placeholder="Full name" className="w-full rounded-xl border border-blue-100 px-4 py-3"/><input required name="email" type="email" placeholder="Email address" className="w-full rounded-xl border border-blue-100 px-4 py-3"/><input required name="password" minLength={8} type="password" placeholder="Password (8+ characters)" className="w-full rounded-xl border border-blue-100 px-4 py-3"/><Button disabled={loading} className="w-full" type="submit">{loading ? "Creating account..." : "Create account"}</Button></form></div></div>;
}
