import type { DashboardData } from "@/lib/types";

export function ReportCenter({ data }: { data?: DashboardData }) {
  const reports = [...(data?.reports ?? []), ...(data?.pdfReports ?? [])];
  return (
    <section className="grid gap-5" id="reports">
      <div className="grid grid-cols-[120px_1fr] gap-7 border-t border-line pt-7 max-md:grid-cols-1">
        <div className="text-6xl text-gold">02</div>
        <h2 className="text-[clamp(36px,5vw,76px)] font-black leading-none">Report center.</h2>
      </div>
      <div className="grid grid-cols-3 gap-4 max-lg:grid-cols-2 max-md:grid-cols-1">
        {reports.map((report) => (
          <article className="glass-panel grid min-h-48 content-between gap-5 p-5" key={`${report.type}-${report.path}`}>
            <div>
              <span className="rounded-full border border-line px-3 py-1 text-xs uppercase tracking-[0.08em] text-gold">{report.type}</span>
              <h3 className="mt-5 break-words text-2xl font-bold">{report.title}</h3>
              <p className="mt-2 text-sm text-[#a9a49a]">{report.date}</p>
            </div>
            <a className="text-sm font-bold text-gold" href={`/${report.path}`}>
              Open artifact
            </a>
          </article>
        ))}
      </div>
    </section>
  );
}

