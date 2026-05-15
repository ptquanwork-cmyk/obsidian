export type SourceRef = {
  label: string;
  url?: string;
  rawPath?: string;
  raw_path?: string;
  archive_path?: string;
};

export type IntelligenceItem = {
  id: string;
  date?: string;
  title: string;
  category: string;
  industry: string;
  geography: string;
  companies: string[];
  themes: string[];
  summary: string;
  details: string;
  marketImpact?: string;
  market_impact?: string;
  risks: string[];
  opportunities: string[];
  source: SourceRef;
  wikiNotes?: Array<{ title: string; path: string }>;
  reports?: Array<{ title: string; path: string; anchor?: string }>;
  tags?: string[];
  processedAt?: string;
};

export type DashboardData = {
  vaultName: string;
  generatedAt: string;
  dashboardVersion: string;
  automation: Record<string, unknown>;
  reports: Array<{ title: string; type: string; date: string; path: string }>;
  pdfReports: Array<{ title: string; type: string; date: string; path: string }>;
  days: Array<{
    date: string;
    headline: string;
    summary: string;
    categories: Array<{
      name: string;
      industries: Array<{
        name: string;
        items: IntelligenceItem[];
      }>;
    }>;
  }>;
};

