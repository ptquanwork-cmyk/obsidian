#!/usr/bin/env python3
"""
JayVault local automation runtime.

Standard-library only:
- serves the dashboard
- exposes /api/refresh
- watches raw/news when requested
- generates wiki notes, reports, dashboard data, and archive movements
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import unicodedata
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
RAW_NEWS = ROOT / "raw" / "news"
OLD_NEWS = ROOT / "raw" / "old news"
WIKI = ROOT / "wiki"
PROCESSED = ROOT / "Processed"
DASHBOARD_JSON = ROOT / "dashboard-data.json"
INDEX_HTML = ROOT / "index.html"
PDF_REPORTS = PROCESSED / "PDF Reports"

CATEGORY_ORDER = [
    "Vietnam Corporate News",
    "International Corporate News",
    "Vietnam Macro",
    "International Macro",
]

INDUSTRY_KEYWORDS = {
    "Real Estate": ["real estate", "dia oc", "bat dong san", "khu do thi", "can gio", "du an", "dat", "vinhomes", "masterise"],
    "Construction": ["construction", "xay dung", "cau", "duong", "ha tang", "cao toc", "metro", "vat lieu"],
    "Banking": ["bank", "ngan hang", "tin dung", "lai suat", "vietcombank", "bidv", "vietinbank", "vpbank", "techcombank"],
    "Securities": ["securities", "chung khoan", "ssi", "vndirect", "broker"],
    "Consumer Goods": ["consumer", "tieu dung", "ban le", "lang nghe", "thu cong", "san pham", "ocOP".lower(), "vinamilk", "masan"],
    "Retail": ["retail", "ban le", "sieu thi", "cua hang", "e-commerce", "thuong mai dien tu"],
    "Technology": ["technology", "cong nghe", "ai", "chip", "data center", "fpt", "software"],
    "Energy": ["energy", "nang luong", "dien", "gas", "lng", "renewable", "solar", "wind"],
    "Manufacturing": ["manufacturing", "san xuat", "factory", "nha may", "khu cong nghiep"],
    "Logistics": ["logistics", "cang", "van tai", "shipping", "kho bai", "supply chain"],
    "Agriculture": ["agriculture", "nong nghiep", "chan nuoi", "gao", "ca phe", "cao su", "thuy san"],
    "Healthcare": ["healthcare", "y te", "benh vien"],
    "Pharmaceutical": ["pharmaceutical", "duoc", "thuoc"],
    "Automotive": ["automotive", "o to", "xe dien", "vinfast", "thaco"],
    "Steel": ["steel", "thep", "hoa phat"],
    "Aviation": ["aviation", "hang khong", "airport", "san bay"],
    "Telecommunications": ["telecom", "vien thong", "viettel", "mobifone"],
}

MACRO_KEYWORDS = [
    "gdp",
    "inflation",
    "lam phat",
    "lai suat",
    "ty gia",
    "fdi",
    "xuat khau",
    "nhap khau",
    "cpi",
    "pmi",
    "tin dung",
    "public investment",
    "dau tu cong",
]

GLOBAL_KEYWORDS = [
    "u.s.",
    "usa",
    "china",
    "trung quoc",
    "europe",
    "global",
    "fed",
    "ecb",
    "asean",
    "japan",
    "korea",
]

COMPANY_KEYWORDS = {
    "Vingroup": ["vingroup", "vinhomes", "vinfast", "vic", "vhm", "vfs"],
    "Masterise Group": ["masterise"],
    "THACO": ["thaco", "truong hai"],
    "FPT": ["fpt"],
    "Vietcombank": ["vietcombank", "vcb"],
    "BIDV": ["bidv", "bid"],
    "VietinBank": ["vietinbank", "ctg"],
    "Techcombank": ["techcombank", "tcb"],
    "VPBank": ["vpbank", "vpb"],
    "Hoa Phat": ["hoa phat", "hpg"],
    "Masan": ["masan", "msn"],
    "Vinamilk": ["vinamilk", "vnm"],
    "SSI": ["ssi"],
    "VNDIRECT": ["vndirect", "vnd"],
}

PROCESS_LOCK = threading.Lock()


def now_local() -> datetime:
    return datetime.now().astimezone()


def iso_now() -> str:
    return now_local().replace(microsecond=0).isoformat()


def today() -> str:
    return now_local().date().isoformat()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def strip_diacritics(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = "".join(ch for ch in normalized if not unicodedata.combining(ch))
    return ascii_text.replace("Đ", "D").replace("đ", "d")


def slugify(value: str, max_len: int = 80) -> str:
    ascii_text = strip_diacritics(value)
    ascii_text = re.sub(r"[^A-Za-z0-9]+", "-", ascii_text).strip("-")
    return (ascii_text[:max_len].strip("-") or "untitled").lower()


def title_filename(value: str, max_len: int = 92) -> str:
    ascii_text = strip_diacritics(value)
    ascii_text = re.sub(r"[^A-Za-z0-9 ]+", " ", ascii_text)
    ascii_text = re.sub(r"\s+", " ", ascii_text).strip()
    words = ascii_text[:max_len].strip().split()
    return " ".join(word[:1].upper() + word[1:] for word in words) or "Untitled"


def normalize_for_match(value: str) -> str:
    return strip_diacritics(value).lower()


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    raw_meta, body = parts[1], parts[2]
    meta: dict[str, Any] = {}
    current_key = ""
    for line in raw_meta.splitlines():
        if not line.strip():
            continue
        if re.match(r"^[A-Za-z_][A-Za-z0-9_-]*:", line):
            key, value = line.split(":", 1)
            current_key = key.strip()
            value = value.strip()
            if value.startswith('"') and value.endswith('"'):
                value = value[1:-1]
            meta[current_key] = value if value else []
        elif line.strip().startswith("-") and current_key:
            item = line.strip()[1:].strip()
            if item.startswith('"') and item.endswith('"'):
                item = item[1:-1]
            if not isinstance(meta.get(current_key), list):
                meta[current_key] = []
            meta[current_key].append(item)
    return meta, body


def markdown_to_plain(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[#*_>`~-]+", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def sentence_excerpt(text: str, fallback: str, max_len: int = 240) -> str:
    plain = markdown_to_plain(text)
    if not plain:
        plain = fallback
    sentences = re.split(r"(?<=[.!?])\s+", plain)
    excerpt = sentences[0] if sentences else plain
    if len(excerpt) > max_len:
        excerpt = excerpt[:max_len].rsplit(" ", 1)[0] + "..."
    return excerpt


def detect_industry(text: str) -> str:
    normalized = normalize_for_match(text)
    scores: dict[str, int] = {}
    for industry, keywords in INDUSTRY_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in normalized)
        if score:
            scores[industry] = score
    if scores:
        return sorted(scores.items(), key=lambda item: (-item[1], item[0]))[0][0]
    return "Other"


def detect_companies(text: str) -> list[str]:
    normalized = normalize_for_match(text)
    companies = [company for company, keywords in COMPANY_KEYWORDS.items() if any(keyword in normalized for keyword in keywords)]
    return sorted(set(companies))


def detect_themes(text: str, industry: str) -> list[str]:
    normalized = normalize_for_match(text)
    themes = []
    if any(word in normalized for word in ["ha tang", "infrastructure", "duong", "cau", "metro", "cao toc"]):
        themes.append("Infrastructure")
    if any(word in normalized for word in ["lai suat", "inflation", "cpi", "gdp", "fdi", "ty gia"]):
        themes.append("Macro Conditions")
    if any(word in normalized for word in ["du lich", "tourism", "heritage", "van hoa", "lang nghe"]):
        themes.append("Tourism and Culture")
    if any(word in normalized for word in ["ai", "digital", "so", "cong nghe", "data"]):
        themes.append("Digital Transformation")
    if industry and industry != "Other":
        themes.append(industry)
    return sorted(set(themes))


def classify_item(text: str, industry: str, companies: list[str]) -> tuple[str, str]:
    normalized = normalize_for_match(text)
    is_global = any(keyword in normalized for keyword in GLOBAL_KEYWORDS)
    is_macro = any(keyword in normalized for keyword in MACRO_KEYWORDS)
    geography = "International" if is_global and "viet nam" not in normalized and "vietnam" not in normalized else "Vietnam"
    if geography == "International":
        return ("International Macro" if is_macro and not companies else "International Corporate News", geography)
    return ("Vietnam Macro" if is_macro and not companies and industry == "Other" else "Vietnam Corporate News", geography)


def wiki_path_for(item: dict[str, Any]) -> Path:
    category = item["category"]
    industry = item["industry"]
    filename = title_filename(item["title"]) + ".md"
    if category == "Vietnam Corporate News":
        return WIKI / "Vietnam Enterprises" / industry / filename
    if category == "International Corporate News":
        return WIKI / "Global Enterprises" / filename
    if category == "Vietnam Macro":
        return WIKI / "Vietnam Macro" / filename
    return WIKI / "Global Macro" / filename


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def load_dashboard_data() -> dict[str, Any]:
    if DASHBOARD_JSON.exists():
        return json.loads(read_text(DASHBOARD_JSON))
    return {
        "vaultName": "Jayvault",
        "generatedAt": iso_now(),
        "dashboardVersion": "2.0.0",
        "automation": {
            "mode": "local-backend",
            "serviceUrl": "http://127.0.0.1:8767",
            "refreshEndpoint": "/api/refresh",
            "dataEndpoint": "/api/dashboard-data",
            "rawWatchPath": "raw/news",
            "archivePath": "raw/old news/YYYY-MM-DD",
            "status": "ready",
        },
        "reports": [],
        "pdfReports": [],
        "days": [],
    }


def save_dashboard_data(data: dict[str, Any]) -> None:
    data["generatedAt"] = iso_now()
    write_text(DASHBOARD_JSON, json.dumps(data, ensure_ascii=False, indent=2))
    update_embedded_dashboard_data(data)


def update_embedded_dashboard_data(data: dict[str, Any]) -> None:
    if not INDEX_HTML.exists():
        return
    html_text = read_text(INDEX_HTML)
    replacement = json.dumps(data, ensure_ascii=False, indent=2)
    pattern = r'(<script id="jayvault-data" type="application/json">\s*)(.*?)(\s*</script>)'
    updated, count = re.subn(pattern, lambda match: match.group(1) + replacement + match.group(3), html_text, count=1, flags=re.S)
    if count:
        write_text(INDEX_HTML, updated)


def flatten_dashboard_items(data: dict[str, Any]) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for day in data.get("days", []):
        for category in day.get("categories", []):
            for industry in category.get("industries", []):
                for item in industry.get("items", []):
                    clone = dict(item)
                    clone["date"] = day.get("date")
                    clone["category"] = item.get("category") or category.get("name")
                    clone["industry"] = item.get("industry") or industry.get("name")
                    items.append(clone)
    return items


def ensure_day(data: dict[str, Any], date_value: str) -> dict[str, Any]:
    for day in data.setdefault("days", []):
        if day.get("date") == date_value:
            return day
    day = {
        "date": date_value,
        "headline": "Daily intelligence updated",
        "summary": "New raw news files were converted into structured market intelligence.",
        "categories": [{"name": category, "industries": []} for category in CATEGORY_ORDER],
    }
    data["days"].append(day)
    return day


def ensure_category(day: dict[str, Any], category_name: str) -> dict[str, Any]:
    for category in day.setdefault("categories", []):
        if category.get("name") == category_name:
            return category
    category = {"name": category_name, "industries": []}
    day["categories"].append(category)
    return category


def ensure_industry(category: dict[str, Any], industry_name: str) -> dict[str, Any]:
    for industry in category.setdefault("industries", []):
        if industry.get("name") == industry_name:
            return industry
    industry = {"name": industry_name, "items": []}
    category["industries"].append(industry)
    return industry


def existing_source_keys(data: dict[str, Any]) -> set[str]:
    keys = set()
    for item in flatten_dashboard_items(data):
        source = item.get("source", {})
        if source.get("url"):
            keys.add(source["url"])
        if source.get("rawPath"):
            keys.add(source["rawPath"])
    return keys


def next_item_id(data: dict[str, Any], date_value: str) -> str:
    count = sum(1 for item in flatten_dashboard_items(data) if item.get("date") == date_value)
    return f"{date_value}-news-{count + 1:03d}"


def build_item(path: Path, data: dict[str, Any], archive_path: Path) -> dict[str, Any]:
    text = read_text(path)
    meta, body = parse_frontmatter(text)
    title = str(meta.get("title") or path.stem)
    source = str(meta.get("source") or "")
    published = str(meta.get("published") or meta.get("created") or today())
    description = str(meta.get("description") or "")
    combined = " ".join([title, description, markdown_to_plain(body)])
    industry = detect_industry(combined)
    companies = detect_companies(combined)
    category, geography = classify_item(combined, industry, companies)
    themes = detect_themes(combined, industry)
    summary = sentence_excerpt(description or body, title, 260)
    details = sentence_excerpt(body, description or title, 420)
    item_id = next_item_id(data, today())
    report_path = f"Processed/Report of news/001 - {today()}.md"
    master_path = f"Processed/MASTER Report/001 - {today()}.md"
    wiki_path = wiki_path_for({"title": title, "category": category, "industry": industry})
    return {
        "id": item_id,
        "title": title,
        "category": category,
        "industry": industry,
        "geography": geography,
        "companies": companies,
        "themes": themes,
        "summary": summary,
        "details": details,
        "marketImpact": market_impact(category, industry, themes),
        "risks": default_risks(category, industry),
        "opportunities": default_opportunities(category, industry, themes),
        "source": {
            "label": source_domain(source) or "Raw news capture",
            "url": source,
            "rawPath": relative(archive_path),
            "published": published,
        },
        "wikiNotes": [{"title": wiki_path.stem, "path": relative(wiki_path)}],
        "reports": [
            {"title": Path(report_path).name, "path": report_path, "anchor": slugify(title)},
            {"title": "MASTER " + Path(master_path).name, "path": master_path, "anchor": "executive-synthesis"},
        ],
        "tags": tags_for(category, industry, themes),
        "processedAt": iso_now(),
    }


def source_domain(url: str) -> str:
    if not url:
        return ""
    try:
        return urlparse(url).netloc.replace("www.", "")
    except Exception:
        return ""


def market_impact(category: str, industry: str, themes: list[str]) -> str:
    if "Macro" in category:
        return "Macro signal for rates, FX, policy expectations, and sector allocation; verify with official data before trading decisions."
    if industry == "Real Estate":
        return "Potential catalyst for land value, project feasibility, construction demand, and related listed property developers."
    if industry == "Banking":
        return "Potential read-through for credit growth, asset quality, liquidity, and bank equity sentiment."
    if "Infrastructure" in themes:
        return "Potential second-order impact on construction, materials, logistics, and local services."
    return "Business intelligence signal; monitor for revenue conversion, policy support, and listed-company exposure."


def default_risks(category: str, industry: str) -> list[str]:
    risks = ["Source may require follow-up verification", "Market impact may be indirect"]
    if industry in {"Real Estate", "Construction"}:
        risks.extend(["Approval and execution timeline risk", "Funding and environmental review risk"])
    if "Macro" in category:
        risks.append("Data revision or policy interpretation risk")
    return risks


def default_opportunities(category: str, industry: str, themes: list[str]) -> list[str]:
    opportunities = ["Add to watchlist for follow-up catalysts"]
    if industry != "Other":
        opportunities.append(f"Track related {industry} companies and sector data")
    if themes:
        opportunities.append(f"Map theme exposure: {', '.join(themes[:3])}")
    return opportunities


def tags_for(category: str, industry: str, themes: list[str]) -> list[str]:
    tags = ["#source/news"]
    if category == "Vietnam Corporate News":
        tags.append("#company/vietnam")
    if category == "International Corporate News":
        tags.append("#company/global")
    if "Macro" in category:
        tags.append("#macro/watchlist")
    if industry and industry != "Other":
        tags.append("#sector/" + slugify(industry))
    tags.extend("#theme/" + slugify(theme) for theme in themes[:5])
    return sorted(set(tags))


def write_wiki_note(item: dict[str, Any]) -> None:
    path = ROOT / item["wikiNotes"][0]["path"]
    path.parent.mkdir(parents=True, exist_ok=True)
    source = item.get("source", {})
    content = f"""---
title: "{item['wikiNotes'][0]['title']}"
date_created: {today()}
date_updated: {today()}
related_companies: {json.dumps(item.get('companies', []), ensure_ascii=False)}
tickers: []
industry: "{item['industry']}"
geography: "{item['geography']}"
category: "{item['category']}"
tags: {json.dumps(item.get('tags', []), ensure_ascii=False)}
source_type:
  - "news"
source_reliability: "High"
status: active
last_processed_from:
  - "{source.get('rawPath', '')}"
  - "{source.get('url', '')}"
---

# {item['wikiNotes'][0]['title']}

## Executive Summary

{item['summary']}

## Key Insights

- {item['details']}
- Market impact: {item['marketImpact']}

## Important Metrics

| Metric | Value | Period | Source | Notes |
|---|---:|---|---|---|
| Source count | 1 | {today()} | {source.get('label', 'Raw source')} | Generated by JayVault automation |

## Risks

{bullet_list(item.get('risks', []))}

## Opportunities

{bullet_list(item.get('opportunities', []))}

## Timeline

| Date | Event | Source |
|---|---|---|
| {source.get('published', today())} | Source article published or captured. | {source.get('label', 'Raw source')} |
| {today()} | Processed into JayVault intelligence workflow. | JayVault automation |

## Related Companies

{bullet_list(item.get('companies', []) or ['No explicit company identified'])}

## Related Notes

- [[{item['wikiNotes'][0]['title']}]]

## Sources

- {source.get('label', 'Raw source')}, {source.get('url', '')}, raw path: `{source.get('rawPath', '')}`.

## AI Expansion Research

This section was generated by the local JayVault automation engine. Treat it as
an initial research scaffold and enrich it with deeper external research when
the item becomes material for investment or strategy decisions.

## Visual References

- Add relevant source images, charts, or PDF pages when available.
"""
    write_text(path, content)


def bullet_list(items: list[str]) -> str:
    if not items:
        return "- None identified."
    return "\n".join(f"- {item}" for item in items)


def append_item(data: dict[str, Any], item: dict[str, Any]) -> None:
    day = ensure_day(data, today())
    category = ensure_category(day, item["category"])
    industry = ensure_industry(category, item["industry"])
    industry.setdefault("items", []).append(item)
    day_items = [entry for entry in flatten_dashboard_items(data) if entry.get("date") == today()]
    if day_items:
        day["headline"] = day_items[0]["title"]
        day["summary"] = synthesize_day_summary(day_items)


def synthesize_day_summary(items: list[dict[str, Any]]) -> str:
    if not items:
        return "No processed intelligence yet."
    industries = ", ".join(sorted(set(item.get("industry", "Other") for item in items))[:4])
    return f"{len(items)} intelligence items were processed across {industries}. The leading narrative is: {items[0].get('summary', items[0].get('title', 'new intelligence'))}"


def report_sequence_path(folder: Path, date_value: str) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    return folder / f"001 - {date_value}.md"


def write_reports(data: dict[str, Any], date_value: str, archive_completed: bool) -> tuple[Path, Path, Path | None]:
    day_items = [item for item in flatten_dashboard_items(data) if item.get("date") == date_value]
    news_report = report_sequence_path(PROCESSED / "Report of news", date_value)
    master_report = report_sequence_path(PROCESSED / "MASTER Report", date_value)
    generated_at = iso_now()
    news_body = render_news_report(day_items, date_value, generated_at, archive_completed)
    master_body = render_master_report(day_items, date_value, generated_at, archive_completed)
    write_text(news_report, news_body)
    write_text(master_report, master_body)
    pdf_artifact = write_pdf_ready_report(master_report, master_body, date_value)
    upsert_report_index(data, "news", date_value, relative(news_report))
    upsert_report_index(data, "master", date_value, relative(master_report))
    if pdf_artifact:
        upsert_pdf_index(data, date_value, relative(pdf_artifact))
    return news_report, master_report, pdf_artifact


def render_news_report(items: list[dict[str, Any]], date_value: str, generated_at: str, archive_completed: bool) -> str:
    grouped = group_items(items)
    sections = []
    for category in CATEGORY_ORDER:
        sections.append(f"## {category}\n")
        industry_map = grouped.get(category, {})
        if not industry_map:
            sections.append("No items processed in this group.\n")
            continue
        for industry, industry_items in industry_map.items():
            sections.append(f"### {industry}\n")
            for item in industry_items:
                sections.append(render_report_item(item))
    return f"""---
title: "Report of news - {date_value}"
report_type: news
sequence: 001
processing_date: {date_value}
generated_at: {generated_at}
source_count: {len(items)}
categories: {json.dumps(sorted(set(item.get('category', '') for item in items)), ensure_ascii=False)}
industries: {json.dumps(sorted(set(item.get('industry', '') for item in items)), ensure_ascii=False)}
geographies: {json.dumps(sorted(set(item.get('geography', '') for item in items)), ensure_ascii=False)}
related_reports:
  - "Processed/MASTER Report/001 - {date_value}.md"
dashboard_updated: true
archive_completed: {str(archive_completed).lower()}
---

# Report of news - {date_value}

## Executive Brief

{synthesize_day_summary(items)}

{''.join(sections)}
## Processing Notes

- Files represented in dashboard: {len(items)}.
- Archive completed: {str(archive_completed).lower()}.
- Generated by: JayVault local automation runtime.
"""


def render_master_report(items: list[dict[str, Any]], date_value: str, generated_at: str, archive_completed: bool) -> str:
    themes = sorted(set(theme for item in items for theme in item.get("themes", [])))
    industries = sorted(set(item.get("industry", "Other") for item in items))
    return f"""---
title: "MASTER Report - {date_value}"
report_type: master
sequence: 001
processing_date: {date_value}
generated_at: {generated_at}
source_count: {len(items)}
categories: {json.dumps(sorted(set(item.get('category', '') for item in items)), ensure_ascii=False)}
industries: {json.dumps(industries, ensure_ascii=False)}
geographies: {json.dumps(sorted(set(item.get('geography', '') for item in items)), ensure_ascii=False)}
related_reports:
  - "Processed/Report of news/001 - {date_value}.md"
dashboard_updated: true
archive_completed: {str(archive_completed).lower()}
---

# MASTER Report - {date_value}

## Executive Synthesis

{synthesize_day_summary(items)}

## Major Narratives

{numbered_list([item.get('title', 'Untitled') for item in items[:5]])}

## Cross-Source Trends

| Trend | Evidence Sources | Affected Sectors | Implication |
|---|---|---|---|
| {', '.join(themes[:3]) or 'No dominant theme'} | {len(items)} processed items | {', '.join(industries[:5]) or 'N/A'} | Monitor for follow-up catalysts and material company exposure |

## Macro Implications

- Vietnam: Monitor infrastructure, sector demand, policy support, and consumer demand implications.
- International: No direct global read-through unless international items are present.
- FX: No direct FX signal unless macro items are present.
- Rates: Watch for credit, investment, and policy transmission signals.
- Commodities: Watch construction, energy, and agriculture-linked demand where relevant.

## Investment Implications

- Positive sectors: {', '.join(industries[:6]) or 'None identified'}.
- Watchlist: {', '.join(sorted(set(company for item in items for company in item.get('companies', [])))[:8]) or 'No explicit companies identified'}.
- Unclear or mixed: Validate source claims and check whether narrative becomes measurable in earnings, volumes, policy approvals, or market prices.

## Key Risks

- Source claims may require follow-up verification.
- Some items may be narrative signals rather than immediate trading catalysts.
- Generated summaries should be reviewed before external distribution.

## Source Reports

- [[Processed/Report of news/001 - {date_value}]]

## Dashboard Update

- Dashboard updated: yes.
- Items represented: {len(items)}.
- Archive completed: {str(archive_completed).lower()}.
"""


def group_items(items: list[dict[str, Any]]) -> dict[str, dict[str, list[dict[str, Any]]]]:
    grouped: dict[str, dict[str, list[dict[str, Any]]]] = {}
    for item in items:
        grouped.setdefault(item.get("category", "Unclassified"), {}).setdefault(item.get("industry", "Other"), []).append(item)
    return grouped


def render_report_item(item: dict[str, Any]) -> str:
    source = item.get("source", {})
    companies = ", ".join(item.get("companies", [])) or "No explicit company identified"
    return f"""#### {item.get('title', 'Untitled')}

Main Thesis:
{item.get('summary', '')}

Key Supporting Points:

- {item.get('details', '')}
- Market impact: {item.get('marketImpact', '')}
- Related companies: {companies}

Implications:

{bullet_list(item.get('opportunities', []))}

Risks:

{bullet_list(item.get('risks', []))}

Source Citations:

- Original source: {source.get('url', '')}
- Raw source: `{source.get('rawPath', '')}`
- Publisher/source label: {source.get('label', '')}
- Processing timestamp: {item.get('processedAt', '')}

"""


def numbered_list(items: list[str]) -> str:
    if not items:
        return "1. No major narratives identified."
    return "\n".join(f"{index}. {item}" for index, item in enumerate(items, start=1))


def upsert_report_index(data: dict[str, Any], report_type: str, date_value: str, path: str) -> None:
    reports = data.setdefault("reports", [])
    reports[:] = [report for report in reports if not (report.get("type") == report_type and report.get("date") == date_value)]
    reports.append({"title": Path(path).name, "type": report_type, "date": date_value, "path": path})


def upsert_pdf_index(data: dict[str, Any], date_value: str, path: str) -> None:
    reports = data.setdefault("pdfReports", [])
    reports[:] = [report for report in reports if report.get("date") != date_value]
    reports.append({"title": Path(path).name, "type": "pdf" if path.lower().endswith(".pdf") else "html-preview", "date": date_value, "path": path})


def write_pdf_ready_report(master_report: Path, markdown_body: str, date_value: str) -> Path | None:
    PDF_REPORTS.mkdir(parents=True, exist_ok=True)
    html_path = PDF_REPORTS / f"001 - {date_value}.html"
    pdf_path = PDF_REPORTS / f"001 - {date_value}.pdf"
    body_html = markdown_to_basic_html(markdown_body)
    html_doc = f"""<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>JayVault MASTER Report {date_value}</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 48px; color: #111; line-height: 1.5; }}
    h1 {{ font-size: 34px; }}
    h2 {{ margin-top: 34px; border-top: 1px solid #ccc; padding-top: 18px; }}
    table {{ border-collapse: collapse; width: 100%; }}
    th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
    code {{ background: #f2f2f2; padding: 2px 4px; }}
  </style>
</head>
<body>{body_html}</body>
</html>"""
    write_text(html_path, html_doc)
    if render_pdf_with_edge(html_path, pdf_path):
        return pdf_path
    return html_path


def markdown_to_basic_html(markdown_body: str) -> str:
    lines = markdown_body.splitlines()
    html_lines = []
    in_list = False
    for line in lines:
        if line.startswith("---"):
            continue
        if line.startswith("# "):
            html_lines.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.startswith("## "):
            html_lines.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.startswith("### "):
            html_lines.append(f"<h3>{html.escape(line[4:])}</h3>")
        elif line.startswith("#### "):
            html_lines.append(f"<h4>{html.escape(line[5:])}</h4>")
        elif line.startswith("- "):
            if not in_list:
                html_lines.append("<ul>")
                in_list = True
            html_lines.append(f"<li>{html.escape(line[2:])}</li>")
        else:
            if in_list:
                html_lines.append("</ul>")
                in_list = False
            if line.strip():
                html_lines.append(f"<p>{html.escape(line)}</p>")
    if in_list:
        html_lines.append("</ul>")
    return "\n".join(html_lines)


def render_pdf_with_edge(html_path: Path, pdf_path: Path) -> bool:
    candidates = [
        Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Microsoft/Edge/Application/msedge.exe",
        Path(os.environ.get("ProgramFiles(x86)", "C:/Program Files (x86)")) / "Microsoft/Edge/Application/msedge.exe",
    ]
    edge = next((candidate for candidate in candidates if candidate.exists()), None)
    if not edge:
        return False
    try:
        subprocess.run(
            [
                str(edge),
                "--headless",
                "--disable-gpu",
                f"--print-to-pdf={pdf_path}",
                html_path.resolve().as_uri(),
            ],
            check=True,
            timeout=45,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return pdf_path.exists()
    except Exception:
        return False


def archive_file(path: Path, archive_path: Path) -> None:
    archive_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path), str(archive_path))


def process_news() -> dict[str, Any]:
    with PROCESS_LOCK:
        data = load_dashboard_data()
        files = sorted(path for path in RAW_NEWS.glob("*") if path.is_file())
        processed: list[str] = []
        skipped: list[str] = []
        errors: list[dict[str, str]] = []
        keys = existing_source_keys(data)
        archive_dir = OLD_NEWS / today()
        pending_archive: list[tuple[Path, Path]] = []

        for path in files:
            try:
                archive_path = archive_dir / path.name
                item = build_item(path, data, archive_path)
                source = item.get("source", {})
                if source.get("url") in keys or source.get("rawPath") in keys:
                    skipped.append(path.name)
                    pending_archive.append((path, archive_path))
                    continue
                write_wiki_note(item)
                append_item(data, item)
                processed.append(path.name)
                pending_archive.append((path, archive_path))
                keys.add(source.get("url", ""))
                keys.add(source.get("rawPath", ""))
            except Exception as exc:
                errors.append({"file": path.name, "error": str(exc)})

        if processed or skipped:
            write_reports(data, today(), archive_completed=False)
            save_dashboard_data(data)
            for source_path, archive_path in pending_archive:
                if source_path.exists():
                    archive_file(source_path, archive_path)
            write_reports(data, today(), archive_completed=True)
            save_dashboard_data(data)

        return {
            "ok": not errors,
            "processed_count": len(processed),
            "skipped_count": len(skipped),
            "processed": processed,
            "skipped": skipped,
            "errors": errors,
            "dashboard": data,
        }


def rebuild_outputs() -> dict[str, Any]:
    with PROCESS_LOCK:
        data = load_dashboard_data()
        dates = sorted({day.get("date") for day in data.get("days", []) if day.get("date")})
        artifacts: list[str] = []
        for date_value in dates:
            news_report, master_report, pdf_artifact = write_reports(data, date_value, archive_completed=True)
            artifacts.extend([relative(news_report), relative(master_report)])
            if pdf_artifact:
                artifacts.append(relative(pdf_artifact))
        save_dashboard_data(data)
        return {
            "ok": True,
            "rebuilt_dates": dates,
            "artifact_count": len(artifacts),
            "artifacts": artifacts,
            "dashboard": data,
        }


class VaultHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.end_headers()

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/status":
            self.send_json({
                "ok": True,
                "vault": str(ROOT),
                "raw_news_count": len([path for path in RAW_NEWS.glob("*") if path.is_file()]),
                "generatedAt": iso_now(),
            })
            return
        if parsed.path == "/api/dashboard-data":
            self.send_json(load_dashboard_data())
            return
        super().do_GET()

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/refresh":
            result = process_news()
            self.send_json(result, status=200 if result.get("ok") else 500)
            return
        self.send_error(404, "Unknown endpoint")

    def send_json(self, payload: dict[str, Any], status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def translate_path(self, path: str) -> str:
        path = unquote(urlparse(path).path)
        if path == "/":
            path = "/index.html"
        return super().translate_path(path)


def watch_loop(interval: float) -> None:
    while True:
        try:
            if any(path.is_file() for path in RAW_NEWS.glob("*")):
                process_news()
        except Exception as exc:
            print(f"[watch] error: {exc}", file=sys.stderr)
        time.sleep(interval)


def serve(host: str, port: int, watch: bool, interval: float) -> None:
    if watch:
        thread = threading.Thread(target=watch_loop, args=(interval,), daemon=True)
        thread.start()
    server = ThreadingHTTPServer((host, port), VaultHandler)
    print(f"JayVault automation server: http://{host}:{port}/index.html")
    print(f"Watching raw/news: {'yes' if watch else 'no'}")
    server.serve_forever()


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="JayVault local automation runtime")
    parser.add_argument("--serve", action="store_true", help="serve dashboard and API")
    parser.add_argument("--watch", action="store_true", help="poll raw/news and process automatically")
    parser.add_argument("--once", action="store_true", help="run one processing pass")
    parser.add_argument("--rebuild", action="store_true", help="rebuild reports, PDF artifacts, and dashboard embedding from dashboard-data.json")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8767)
    parser.add_argument("--interval", type=float, default=5.0)
    args = parser.parse_args()

    if args.once:
        print(json.dumps(process_news(), ensure_ascii=False, indent=2))
    if args.rebuild:
        print(json.dumps(rebuild_outputs(), ensure_ascii=False, indent=2))
    if args.serve:
        serve(args.host, args.port, args.watch, args.interval)
    if not args.once and not args.rebuild and not args.serve:
        parser.print_help()


if __name__ == "__main__":
    main()
