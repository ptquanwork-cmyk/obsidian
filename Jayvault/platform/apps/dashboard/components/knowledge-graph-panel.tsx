import type { IntelligenceItem } from "@/lib/types";

export function KnowledgeGraphPanel({ items }: { items: IntelligenceItem[] }) {
  const companies = Array.from(new Set(items.flatMap((item) => item.companies)));
  const industries = Array.from(new Set(items.map((item) => item.industry)));
  const themes = Array.from(new Set(items.flatMap((item) => item.themes)));

  return (
    <section className="grid gap-5" id="graph">
      <div className="grid grid-cols-[120px_1fr] gap-7 border-t border-line pt-7 max-md:grid-cols-1">
        <div className="text-6xl text-gold">04</div>
        <h2 className="text-[clamp(36px,5vw,76px)] font-black leading-none">Knowledge graph.</h2>
      </div>
      <div className="grid grid-cols-3 gap-4 max-lg:grid-cols-1">
        {[
          ["Companies", companies],
          ["Industries", industries],
          ["Themes", themes]
        ].map(([label, values]) => (
          <article className="glass-panel p-5" key={label as string}>
            <h3 className="text-2xl font-bold">{label as string}</h3>
            <div className="mt-5 flex flex-wrap gap-2">
              {(values as string[]).map((value) => (
                <span className="rounded-full border border-line px-3 py-1 text-sm text-gold" key={value}>
                  {value}
                </span>
              ))}
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}

