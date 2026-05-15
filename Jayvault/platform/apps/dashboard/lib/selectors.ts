import type { DashboardData, IntelligenceItem } from "@/lib/types";

export function flattenItems(data?: DashboardData): IntelligenceItem[] {
  if (!data) return [];
  return data.days.flatMap((day) =>
    day.categories.flatMap((category) =>
      category.industries.flatMap((industry) =>
        industry.items.map((item) => ({
          ...item,
          date: day.date,
          category: item.category ?? category.name,
          industry: item.industry ?? industry.name
        }))
      )
    )
  );
}

