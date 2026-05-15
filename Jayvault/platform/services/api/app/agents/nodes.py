from __future__ import annotations

import re

from app.agents.state import IntelligenceState


def intake_node(state: IntelligenceState) -> IntelligenceState:
    content = state.get("content", "")
    title = state.get("metadata", {}).get("title") or "Untitled Source"
    return {**state, "thesis": f"{title} is a new intelligence source requiring classification."}


def classification_node(state: IntelligenceState) -> IntelligenceState:
    text = " ".join([state.get("metadata", {}).get("title", ""), state.get("content", "")]).lower()
    is_vietnam = any(token in text for token in ["vietnam", "việt nam", "tp.hcm", "hà nội", "can gio"])
    is_macro = any(token in text for token in ["gdp", "inflation", "cpi", "fdi", "interest rate", "lãi suất"])
    category = "Vietnam Macro" if is_vietnam and is_macro else "Vietnam Corporate News" if is_vietnam else "International Macro" if is_macro else "International Corporate News"
    industry = "Real Estate" if any(token in text for token in ["real estate", "bất động sản", "khu đô thị", "can gio"]) else "Other"
    return {**state, "category": category, "geography": "Vietnam" if is_vietnam else "International", "industries": [industry]}


def summarization_node(state: IntelligenceState) -> IntelligenceState:
    content = re.sub(r"\s+", " ", state.get("content", "")).strip()
    title = state.get("metadata", {}).get("title") or "Untitled Source"
    excerpt = content[:420] if content else title
    return {
        **state,
        "summary": f"{title} matters because it may affect sector positioning, market expectations, or policy-sensitive narratives.",
        "details": excerpt,
        "market_impact": "Requires analyst validation before investment action.",
        "risks": ["Source requires verification", "Market impact may be indirect"],
        "opportunities": ["Add to watchlist", "Map related companies and themes"],
    }


def wiki_node(state: IntelligenceState) -> IntelligenceState:
    title = state.get("metadata", {}).get("title") or "Untitled Source"
    return {**state, "wiki_path": f"wiki/AI Inbox/{title}.md"}


def report_node(state: IntelligenceState) -> IntelligenceState:
    return {**state, "report_refs": [{"type": "news", "path": "Processed/Report of news"}]}

