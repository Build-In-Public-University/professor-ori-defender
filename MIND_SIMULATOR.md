# Mind simulator renderer

This repo renders Defender's profile from public-safe receipts and a projection memory file.

The contract:

1. Receipts stay in derived data files.
2. The projection memory states the best legible version of the public surface.
3. The renderer fills the README and HTML page from that memory.
4. Raw archives stay out of git.
5. Defender is treated as a public surface, not as a proven single-author identity.

Files:

- `profile.json` — base ORI/public profile metadata.
- `data/defender-public-summary.json` — derived summary from public X, Substack, ORI Discord summaries, and transaction receipts. No raw JSONL or Discord text.
- `data/mind-memory.json` — projection memory: voice model, thesis, teaching sections, and receipt-backed claims.
- `scripts/render_mind_profile.py` — deterministic renderer.

Run:

```bash
python3 scripts/render_mind_profile.py
```

Boundary checks before publishing:

- no `*.jsonl` or `*.ndjson`
- no raw Discord message text
- no numeric Discord IDs
- no `.env` or credential files
- no stronger identity claim than the public receipts support

The renderer is deliberately simple. The judgment belongs in the memory file, where it can be inspected, corrected, and replaced.
