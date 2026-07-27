export const APP_NAME = "VeriNews AI";
export const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";
export const USE_MOCK_API = process.env.NEXT_PUBLIC_USE_MOCK_API !== "false";

export const NAV_ITEMS = [
  { label: "Analyze", href: "/analyze" },
  { label: "Dashboard", href: "/dashboard" },
  { label: "Monitoring", href: "/monitoring" },
  { label: "History", href: "/history" },
];
