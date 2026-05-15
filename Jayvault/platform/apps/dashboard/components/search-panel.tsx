"use client";

import { useState } from "react";
import { useSearch } from "@/lib/api";

export function SearchPanel() {
  const [query, setQuery] = useState("");
  const search = useSearch(query);

  return (
    <section className="grid gap-5" id="search">
      <div className="grid grid-cols-[120px_1fr] gap-7 border-t border-line pt-7 max-md:grid-cols-1">
        <div className="text-6xl text-gold">03</div>
        <h2 className="text-[clamp(36px,5vw,76px)] font-black leading-none">Semantic search.</h2>
      </div>
      <div className="glass-panel p-5">
        <input
          className="min-h-12 w-full rounded-system border border-line bg-black/30 px-4 text-white outline-none"
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Search company, industry, macro topic, source..."
          value={query}
        />
        <div className="mt-5 grid gap-2">
          {(search.data ?? []).map((result, index) => (
            <pre className="overflow-auto rounded-system border border-line bg-black/30 p-4 text-xs" key={index}>
              {JSON.stringify(result, null, 2)}
            </pre>
          ))}
        </div>
      </div>
    </section>
  );
}

