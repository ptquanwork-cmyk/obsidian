import type { DashboardData } from "@/lib/types";

export function DailyIntelligence({ data }: { data?: DashboardData }) {
  const day = data?.days?.[0];
  if (!day) {
    return <section className="glass-panel p-8">No intelligence generated yet.</section>;
  }

  return (
    <section className="grid gap-5" id="daily">
      <div className="grid grid-cols-[120px_1fr] gap-7 border-t border-line pt-7 max-md:grid-cols-1">
        <div className="text-6xl text-gold">01</div>
        <h2 className="text-[clamp(36px,5vw,76px)] font-black leading-none">Daily news intelligence.</h2>
      </div>
      <article className="glass-panel grid grid-cols-[1fr_260px] gap-7 p-7 max-lg:grid-cols-1">
        <div>
          <p className="eyebrow">{day.date}</p>
          <h3 className="mt-3 text-4xl font-bold leading-tight">{day.headline}</h3>
          <p className="mt-4 text-[#d9d1c2]">{day.summary}</p>
        </div>
        <div className="border-l border-line pl-6 max-lg:border-l-0 max-lg:border-t max-lg:pl-0 max-lg:pt-6">
          <p className="eyebrow">Categories</p>
          <div className="mt-3 grid gap-2">
            {day.categories.map((category) => (
              <div className="flex justify-between border-b border-line py-2" key={category.name}>
                <span>{category.name}</span>
                <span className="text-gold">{category.industries.reduce((sum, ind) => sum + ind.items.length, 0)}</span>
              </div>
            ))}
          </div>
        </div>
      </article>
      <div className="grid gap-3">
        {day.categories.map((category, categoryIndex) => (
          <details className="glass-panel overflow-hidden" key={category.name} open={categoryIndex === 0}>
            <summary className="grid min-h-20 grid-cols-[1fr_auto] items-center gap-4 p-5">
              <h3 className="text-2xl font-bold">{category.name}</h3>
              <span className="rounded-full border border-line px-3 py-1 text-sm text-gold">
                {category.industries.reduce((sum, ind) => sum + ind.items.length, 0)} nodes
              </span>
            </summary>
            {category.industries.map((industry) => (
              <div className="grid grid-cols-[220px_1fr] gap-4 border-t border-line p-5 max-md:grid-cols-1" key={industry.name}>
                <div className="eyebrow">{industry.name}</div>
                <div className="grid gap-3">
                  {industry.items.map((item) => (
                    <details className="rounded-system border border-line bg-white/5 p-4" key={item.id}>
                      <summary className="grid grid-cols-[1fr_auto] gap-4">
                        <div>
                          <div className="font-bold">{item.title}</div>
                          <div className="mt-2 text-sm text-[#a9a49a]">{item.summary}</div>
                        </div>
                        <span className="text-sm text-gold">{item.geography}</span>
                      </summary>
                      <div className="mt-4 grid gap-3 border-t border-line pt-4 text-sm text-[#d9d1c2]">
                        <p>{item.details}</p>
                        <p>{item.marketImpact ?? item.market_impact}</p>
                      </div>
                    </details>
                  ))}
                </div>
              </div>
            ))}
          </details>
        ))}
      </div>
    </section>
  );
}

