#!/usr/bin/env python3
"""The Daily Solana Research Formula.

A deterministic program: it writes one practical AI workflow formula for
automating daily Solana market research and alerting to /output/entry.txt.

No network, no wall clock, no randomness. The text is fixed in this file,
so every run (dev, final, replay) produces the exact same entry.
"""

from pathlib import Path

FORMULA = (
    "DAILY SOLANA RESEARCH FORMULA \u2014 06:00 UTC, GitHub Actions cron. "
    "1 INGEST: CoinGecko SOL price & 7d volume; Helius RPC tx count & "
    "active wallets; Birdeye DEX volume; LunarCrush sentiment; Dune SOL "
    "net flows. "
    "2 SCORE: z-score each vs 30-day mean; flag |z|>=2. "
    "3 DECIDE: 2+ flags same direction = SIGNAL, else NOISE. "
    "4 ALERT: Telegram bot, one msg per signal, 4h dedup key, quiet "
    "22:00-06:00 UTC except SOL move >8%. "
    "5 LOG: JSONL to SQLite; weekly model cost cap $5 (OpenRouter "
    "glm-5.3-flash). "
    "6 FAILSAFE: retry 3x exponential backoff; missing feed = skip & log; "
    "alert on 2 consecutive failures."
)

MAX_CHARS = 600


def main() -> None:
    """Write the formula to /output/entry.txt and self-check the gate."""
    text = FORMULA
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(text)} chars, gate needs 1-{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
