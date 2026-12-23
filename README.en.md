# Takamimusuhi

[日本語](./README.md) · **English** · [Research workflow](./RESEARCH.md) · [Research synthesis](./RESEARCH_SYNTHESIS.md) · [Experiment disposition audit](./docs/research/experiment-dispositions-2026-11-08.md)

**Independent cognitive-organ, artificial-organism, and continuity experiments separated from the core runtime and live services.**

Named after *Takamimusuhi-no-Kami* from the *Kojiki* — the generative counterpart to *Kamimusuhi*.

## Three-Repository Split

| Layer | Repository | Responsibility |
|---|---|---|
| **Core** | [Kamimusuhi](https://github.com/eightman999/kamimusuhi) | Continuity kernel, SQLite persistence, authority boundaries, organ admission contracts (Rust) |
| **Experiment** | **Takamimusuhi** (this repo) | Cognitive-organ experiments, negative/invalidated results, surveys, disposition ledger, manuscripts |
| **Service** | [Amatsukaze](https://github.com/eightman999/Amatsukaze) | Resident dialogue service, community small-model integration, and inference gateway built on Kamimusuhi |

**Synthetic PASS results are research evidence, not production approval.** Current production admission is tracked in [`knowledge/experiment-dispositions.json`](./knowledge/experiment-dispositions.json). Negative results and protocol invalidations are preserved unaltered.

## Verify Dispositions & Evidence Hashes

Requires only Python 3 standard library:

```bash
python3 scripts/verify_dispositions.py
```

## Origin & License

Split with preserved Git history from [Kamimusuhi](https://github.com/eightman999/kamimusuhi).

[MIT License](./LICENSE) · [Licensing scope](./LICENSING.md) · [Third-party notices](./THIRD_PARTY_NOTICES.md) · [Citation](./CITATION.cff)
