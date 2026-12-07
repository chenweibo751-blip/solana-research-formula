import os

ENTRY = (
    "07:00 UTC: 1) Birdeye/Jupiter price+volume (SOL, top-50 SPL), "
    "Helius webhooks (transfers >$250k, validator delinquency), Pyth oracle "
    "deviation. 2) pandas z-scores vs 30d; flag only if |z|>2.5 AND price + "
    "flow agree-single-source spikes = noise, logged only. "
    "3) Claude briefs flags (200 words, numbers cited); none = 'quiet day'. "
    "4) Telegram P1: SOL +/-5%/1h, oracle dev >1.5%, delinquency >5%; else "
    "08:00 digest. Dedup hash(signal+day) in SQLite, repeats suppressed 6h "
    "unless re-crossed higher. 5) Retry 3x backoff; >15min stale = 'feed "
    "down', never brief stale; LLM-on-flags-only, ~$0.02/day."
)


def main():
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
