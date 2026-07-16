#!/usr/bin/env python3
"""Render Defender's Build In Public University projection from public receipts."""
from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text())


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def receipts(root: Path) -> dict[str, Any]:
    return {
        "profile": load_json(root / "profile.json"),
        "summary": load_json(root / "data" / "defender-public-summary.json"),
        "mind": load_json(root / "data" / "mind-memory.json"),
    }


def render_readme(data: dict[str, Any]) -> str:
    profile = data["profile"]
    summary = data["summary"]
    mind = data["mind"]
    twitter = summary["twitter"]
    discord = summary["ori_discord"]
    substack = summary["substack"]

    sections = "\n\n".join(
        f"## {section['heading']}\n\n{section['body']}" for section in mind["template"]["sections"]
    )
    memory = "\n".join(
        f"- {item['name']}: {item['claim']}\n  - Receipt: {item['receipt']}" for item in mind["memory"]
    )
    themes = "\n".join(
        f"| {name} | {count} |" for name, count in twitter["theme_counts"].items()
    )
    tweets = "\n".join(
        f"- {t['created_at']} — {t['text']} ([source]({t['url']}))" for t in twitter["selected_public_tweets"][:8]
    )
    posts = "\n".join(
        f"- [{p['title']}]({p['source']}) — {p['date'][:10]}, {p['word_count']} words" for p in substack["posts"]
    )
    known_relationships = [r for r in discord["top_relationships"] if not str(r["with"]).startswith("unknown_user_")]
    relationships = "\n".join(
        f"- {r['with']} — {r['weight']} public shard relationship weight" for r in known_relationships[:8]
    )

    return f"""# {mind['display_name']}

> Modeled public projection for `Defender`. Built from public-safe receipts, not raw archives.

{mind['projection_boundary']}

---

# {mind['template']['hero_title']}

{mind['template']['hero_subtitle']}

{mind['core_thesis']}

{sections}

## What the receipts say

- ORI public mirror messages: `{profile.get('message_count')}`
- ORI Defender public shard messages: `{discord.get('shard_messages')}`
- Visible X/Twitter rows: `{twitter.get('tweet_rows_visible')}`
- Non-retweet text rows: `{twitter.get('non_retweet_text_rows')}`
- X/Twitter date range: `{twitter['date_range']['first']}` to `{twitter['date_range']['last']}`
- Visible engagement total: {twitter['visible_metrics_total']['likes_visible']} likes, {twitter['visible_metrics_total']['reposts_visible']} reposts
- Substack posts summarized: `{substack.get('post_count')}`
- Professor gate: {profile.get('professor_gate')}

## Memory loaded into the projection

{memory}

## Recurrent public signal counts

| Signal | Count proxy |
|---|---:|
{themes}

## Public Substack surface

{posts}

## ORI relationship surface

{relationships}

## Selected public X receipts

{tweets}

## Boundary

This page is a projection system output. It is trying to make the best organized version of the public material legible. It should be corrected or removed if the person asks. It does not publish the raw Community Archive JSONL, raw Discord text, numeric Discord IDs, private exports, credentials, hidden DMs, or private affiliation claims.

Generated from `{mind['schema']}`.
"""


def render_html(data: dict[str, Any]) -> str:
    profile = data["profile"]
    summary = data["summary"]
    mind = data["mind"]
    twitter = summary["twitter"]
    discord = summary["ori_discord"]
    substack = summary["substack"]
    css = """
:root{color-scheme:dark;--bg:#070807;--panel:#111712;--text:#f4f1e8;--muted:#aaa899;--line:#314033;--green:#9be27d;--gold:#e8c36a;--blue:#8ecbff}*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at top left,#18331f 0,#070807 34rem);color:var(--text);font-family:ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;line-height:1.58}main{max-width:1120px;margin:0 auto;padding:48px 20px 80px}.hero,.card,.section{border:1px solid var(--line);background:rgba(17,23,18,.9);border-radius:22px;padding:28px}.eyebrow{color:var(--green);text-transform:uppercase;letter-spacing:.16em;font-size:.78rem;font-weight:900}h1{font-size:clamp(2.35rem,6vw,5.2rem);line-height:.95;margin:.35em 0;max-width:980px}h2{color:var(--green);margin:0 0 12px}a{color:var(--blue)}.muted{color:var(--muted)}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin:22px 0}.stack{display:grid;gap:16px}.metric{font-size:2rem;color:var(--gold);font-weight:950}.cta{display:inline-block;margin:14px 10px 0 0;background:var(--green);color:#071007;text-decoration:none;padding:12px 17px;border-radius:999px;font-weight:950}.ghost{background:transparent;color:var(--green);border:1px solid var(--green)}li{margin:.4rem 0}blockquote{border-left:3px solid var(--gold);padding-left:14px;color:#e7e0d4;margin:18px 0}.receipt{font-size:.9rem;color:var(--muted)}
"""
    sections = "".join(
        f"<section class='section'><h2>{esc(s['heading'])}</h2><p>{esc(s['body'])}</p></section>" for s in mind["template"]["sections"]
    )
    stats = [
        ("ORI messages", profile.get("message_count")),
        ("X rows", twitter.get("tweet_rows_visible")),
        ("non-retweet rows", twitter.get("non_retweet_text_rows")),
        ("Substack posts", substack.get("post_count")),
    ]
    cards = "".join(f"<div class='card'><div class='metric'>{esc(v)}</div><div>{esc(k)}</div></div>" for k, v in stats)
    themes = "".join(f"<li><b>{esc(k)}</b>: {esc(v)} count proxy</li>" for k, v in twitter["theme_counts"].items())
    posts = "".join(f"<li><a href='{esc(p['source'])}'>{esc(p['title'])}</a> — {esc(p['date'][:10])}</li>" for p in substack["posts"])
    tweets = "".join(f"<blockquote>{esc(t['text'])}</blockquote><p class='receipt'>{esc(t['created_at'])} · <a href='{esc(t['url'])}'>source</a></p>" for t in twitter["selected_public_tweets"][:5])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(mind['display_name'])} — mind projection</title><style>{css}</style></head><body><main><section class="hero"><div class="eyebrow">Build In Public University · mind projection</div><h1>{esc(mind['template']['hero_title'])}</h1><p class="muted">{esc(mind['template']['hero_subtitle'])}</p><p>{esc(mind['projection_boundary'])}</p><a class="cta" href="{esc(profile['professor_gate'])}">Open professor gate →</a><a class="cta ghost" href="https://x.com/DefenderOfBasic">X surface →</a></section><div class="grid">{cards}</div><div class="stack">{sections}</div><section class="section"><h2>Receipts loaded</h2><ul>{themes}</ul></section><section class="section"><h2>Substack surface</h2><ul>{posts}</ul></section><section class="section"><h2>Selected X receipts</h2>{tweets}</section><section class="section"><h2>Boundary</h2><p>This is a public projection, not a private mind read. Raw archives stay out of the repo.</p></section></main></body></html>\n"""


def update_profile(data: dict[str, Any]) -> dict[str, Any]:
    profile = data["profile"]
    mind = data["mind"]
    profile["external_links"] = {
        "x": "https://x.com/DefenderOfBasic",
        "substack": "https://defenderofthebasic.substack.com/",
        "defender_head": "https://github.com/leo-guinan/defender-head",
        "mind_lab_defender": "https://github.com/leo-guinan/mind-lab-defender",
        "community_archive": "https://fabxmporizzqflnftavs.supabase.co/storage/v1/object/public/archives/defenderofbasic/archive.json",
    }
    profile["mind_projection"] = {
        "schema": mind["schema"],
        "display_name": mind["display_name"],
        "role": mind["role"],
        "core_thesis": mind["core_thesis"],
        "projection_boundary": mind["projection_boundary"],
        "voice_model": mind["voice_model"],
        "memory_items": len(mind["memory"]),
        "renderer": "scripts/render_mind_profile.py",
    }
    return profile


def main() -> None:
    data = receipts(ROOT)
    (ROOT / "README.md").write_text(render_readme(data))
    (ROOT / "index.html").write_text(render_html(data))
    (ROOT / "profile.json").write_text(json.dumps(update_profile(data), indent=2, ensure_ascii=False) + "\n")
    print("rendered mind projection for defender")


if __name__ == "__main__":
    main()
