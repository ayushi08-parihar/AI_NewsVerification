"use client";
import { useState } from "react";
import { Button } from "@/components/ui/Button";
import { Alert } from "@/components/ui/Alert";
export default function Register(){const[done,setDone]=useState(false);return <div className="mx-auto max-w-md px-5 py-16"><div className="glass rounded-3xl p-7"><h1 className="text-3xl font-black">Create account</h1>{done&&<div className="mt-4"><Alert type="success">Demo registration complete.</Alert></div>}<form onSubmit={e=>{e.preventDefault();setDone(true)}} className="mt-6 space-y-4"><input required placeholder="Full name" className="w-full rounded-xl border border-blue-100 px-4 py-3"/><input required type="email" placeholder="Email address" className="w-full rounded-xl border border-blue-100 px-4 py-3"/><input required type="password" placeholder="Password" className="w-full rounded-xl border border-blue-100 px-4 py-3"/><Button className="w-full" type="submit">Create account</Button></form></div></div>}
