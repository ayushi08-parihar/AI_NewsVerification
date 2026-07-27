import axios from "axios";
import { API_URL } from "@/lib/constants";

export const apiClient = axios.create({
  baseURL: API_URL,
  timeout: 45_000,
  headers: { "Content-Type": "application/json" },
});
