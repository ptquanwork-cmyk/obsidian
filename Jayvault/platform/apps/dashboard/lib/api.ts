"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import type { DashboardData } from "@/lib/types";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {})
    }
  });
  if (!response.ok) {
    throw new Error(`API request failed: ${response.status}`);
  }
  return response.json() as Promise<T>;
}

export function useDashboard() {
  return useQuery({
    queryKey: ["dashboard"],
    queryFn: async () => {
      const envelope = await request<{ data: DashboardData }>("/api/v1/dashboard");
      return envelope.data;
    }
  });
}

export function useRefresh() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: () =>
      request("/api/v1/ingest/refresh", {
        method: "POST",
        body: JSON.stringify({ source_type: "news", force_reprocess: false })
      }),
    onSuccess: () => client.invalidateQueries({ queryKey: ["dashboard"] })
  });
}

export function useSearch(query: string) {
  return useQuery({
    queryKey: ["search", query],
    enabled: query.trim().length > 0,
    queryFn: async () => {
      const envelope = await request<{ data: unknown[] }>(`/api/v1/search?q=${encodeURIComponent(query)}`);
      return envelope.data;
    }
  });
}

