"use client";

import { AnimatePresence, motion } from "framer-motion";
import { RefreshCcw } from "lucide-react";
import { useDashboard, useRefresh } from "@/lib/api";
import { flattenItems } from "@/lib/selectors";
import { DailyIntelligence } from "@/components/daily-intelligence";
import { KnowledgeGraphPanel } from "@/components/knowledge-graph-panel";
import { ReportCenter } from "@/components/report-center";
import { SearchPanel } from "@/components/search-panel";

export default function HomePage() {
  const dashboard = useDashboard();
  const refresh = useRefresh();
  const data = dashboard.data;
  const items = flattenItems(data);

  return (
    <main className="min-h-screen">
      <nav className="sticky top-0 z-40 border-b border-line/80 bg-ink/70 backdrop-blur-xl">
        <div className="mx-auto grid min-h-20 w-[min(1540px,calc(100%-48px))] grid-cols-[240px_1fr_auto] items-center gap-6 max-lg:grid-cols-1 max-lg:py-4">
          <div>
            <div className="text-sm font-bold uppercase tracking-[0.08em]">JayVault</div>
            <div className="eyebrow">Market Intelligence OS</div>
          </div>
          <div className="flex justify-center gap-7 text-xs uppercase tracking-[0.08em] text-[#a9a49a] max-lg:hidden">
            <a href="#daily">Daily Intelligence</a>
            <a href="#reports">Reports</a>
            <a href="#search">Search</a>
            <a href="#graph">Knowledge Graph</a>
          </div>
          <button
            className="inline-flex min-h-11 items-center justify-center gap-2 rounded-system border border-gold/50 bg-gold px-4 text-sm font-bold text-black transition-transform active:scale-[0.98]"
            disabled={refresh.isPending}
            onClick={() => refresh.mutate()}
            type="button"
          >
            <RefreshCcw size={16} />
            {refresh.isPending ? "Syncing" : "Refresh Data"}
          </button>
        </div>
      </nav>

      <section className="mx-auto grid min-h-[620px] w-[min(1540px,calc(100%-48px))] grid-cols-[1fr_390px] items-end gap-14 py-20 max-xl:grid-cols-1">
        <div>
          <p className="eyebrow">{items.length} nodes | {data?.generatedAt ?? "loading"}</p>
          <h1 className="mt-5 max-w-6xl text-[clamp(56px,9vw,132px)] font-black leading-[0.96] text-balance">
            News enters raw. <em className="font-medium text-gold">Conviction exits structured.</em>
          </h1>
        </div>
        <div className="glass-panel p-5">
          <p className="text-lg text-[#d9d1c2]">
            AI-powered Obsidian intelligence layer for market research, reports, PDFs,
            semantic search, and traceable source attribution.
          </p>
        </div>
      </section>

      <section className="mx-auto grid w-[min(1540px,calc(100%-48px))] grid-cols-4 border-y border-line max-md:grid-cols-2">
        {[
          ["Items", items.length],
          ["Reports", (data?.reports?.length ?? 0) + (data?.pdfReports?.length ?? 0)],
          ["Companies", new Set(items.flatMap((item) => item.companies)).size],
          ["Themes", new Set(items.flatMap((item) => item.themes)).size]
        ].map(([label, value]) => (
          <div className="border-r border-line p-7 last:border-r-0" key={label}>
            <div className="text-6xl font-bold tabular-nums">{value}</div>
            <div className="eyebrow mt-3">{label}</div>
          </div>
        ))}
      </section>

      <div className="mx-auto grid w-[min(1540px,calc(100%-48px))] gap-20 py-16">
        <AnimatePresence mode="wait">
          {dashboard.isLoading ? (
            <motion.div className="glass-panel p-8" initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
              Loading intelligence layer...
            </motion.div>
          ) : (
            <motion.div initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} className="grid gap-20">
              <DailyIntelligence data={data} />
              <ReportCenter data={data} />
              <SearchPanel />
              <KnowledgeGraphPanel items={items} />
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </main>
  );
}

