# 高御産巣日 / Takamimusuhi

**日本語** · [English](./README.en.md) · [研究ワークフロー](./RESEARCH.md) · [サーベイ蒸留](./RESEARCH_SYNTHESIS.md) · [実験の採否監査](./docs/research/experiment-dispositions-2026-11-08.md)

**認知器官・人工個体・継続性に関する独立した実験と検証記録を集めた研究リポジトリです。**

名前は『古事記』の造化三神のひとり「高御産巣日神」に由来します。生成と試行を担う研究の場として、基盤（Core）および運用サービス（Service）から分離しています。

## 3リポジトリ体制

| 役割 | リポジトリ | 担当 |
|---|---|---|
| **Core** | [Kamimusuhi](https://github.com/eightman999/kamimusuhi) | 個体・継続性カーネル・SQLite永続化・権限境界・器官昇格契約（Rust） |
| **Experiment** | **Takamimusuhi**（このリポジトリ） | 認知器官の基礎研究、負の結果・無効化記録、サーベイ、採否台帳、論文草稿 |
| **Service** | [Amatsukaze](https://github.com/eightman999/Amatsukaze) | Kamimusuhi 上に載る常駐対話・コミュニティ小モデル統合・推論ゲートウェイ |

**合成課題の PASS は研究証拠であり、そのまま本番採用を意味しません。** 実験の昇格判定は [`knowledge/experiment-dispositions.json`](./knowledge/experiment-dispositions.json) で管理し、負の結果やプロトコル欠陥による無効化記録も改変せず保存します。

## 主な研究系統（23ディレクトリ）

| 系統 | 主題 | 現在の判断（2026-11-08 監査） | 主な記録 |
|---|---|---|---|
| **H0** | 人工恒常性（内部変数の自己調整） | 本番評価候補（未承認 / Shadow） | [H0_RESULTS.md](./experiments/h0/reports/H0_RESULTS.md) |
| **R0** | 学習メモリゲート（有限スロットの記銘・想起） | 本番評価候補（未承認 / Shadow） | [R0_RESULTS.md](./experiments/r0/reports/R0_RESULTS.md) |
| **S0** | 自己 / 世界の因果分離 | 研究継続（Shadow） | [S0_RESULTS.md](./experiments/s0/reports/S0_RESULTS.md) |
| **T0** | 外部時計なしの時間感覚（v2） | 研究継続（Shadow） | [T0_RESULTS.md](./experiments/t0/reports/T0_RESULTS.md) |
| **O0** | 遮蔽下の物体永続性 | 凍結（Shadow） | [O0_RESULTS.md](./experiments/o0/reports/O0_RESULTS.md) |
| **U0** | 欲求駆動メモリ（H0 × R0 結合） | 凍結 | [U0_COMPACT_RESULTS.md](./experiments/u0/reports/U0_COMPACT_RESULTS.md) |
| **G0 / G0-v4 / v5 / v6** | 無教師創発グラウンディング | G0〜v5 棄却 / v6-r2 継続 | [experiments/g0_v6/README.md](./experiments/g0_v6/README.md) |
| **P0** | 予測驚きによる選択的注意 | 棄却（方式限定） | [P0_RESULTS.md](./experiments/p0/reports/P0_RESULTS.md) |
| **CX0** | 合成皮質による器官統合 | 棄却（方式限定、lesion法は保持） | [CX0_OVERNIGHT_REPORT.md](./experiments/cx0/reports/CX0_OVERNIGHT_REPORT.md) |
| **K0-E / E2 / F / F2** | 非言語脳幹・機械的内受容 | 凍結 | [K0_F_REPORT.md](./experiments/k0_f_interoception/results/20260910/K0_F_REPORT.md) |
| **MIOBA / A3 / BODY0** | ハエコネクトーム生物物理・閉ループ制御 | 凍結（常駐とは別研究） | [BODY0_CLOSED_LOOP_REPORT.md](./docs/experiments/BODY0_CLOSED_LOOP_REPORT.md) |
| **C0 / FI0–FI3 / X0** | 継続性・忠実性・クロスモーダル結合 | 継続 / 凍結 | [experiment-dispositions-2026-11-08.md](./docs/research/experiment-dispositions-2026-11-08.md) |

## 台帳と証拠ハッシュの検証

外部依存なしの Python 3 標準ライブラリで、全実験ディレクトリの網羅性・昇格ポリシー・証拠ファイルの SHA-256 を検証できます。

```bash
python3 scripts/verify_dispositions.py
```

## リポジトリ構成

- `experiments/` — 23系統の実験コード・設定・結果レポート
- `knowledge/` — 機械可読な採否台帳（`experiment-dispositions.json`）と知見索引
- `docs/experiments/` — MIOBA / A3 / BODY0 などの実験報告書
- `docs/research/` — 実験履歴（`history.md`）、監査記録、FIO 比較調査
- `docs/daily-surveys/`・`docs/hourly-blindspot-surveys/`・`docs/field-notes/` — 文献サーベイと観測記録
- `docs/persona/` — ペルソナ研究資料
- `papers/`・`data/` — 論文原稿・データ来歴の境界

## 出自・ライセンス

本リポジトリは [Kamimusuhi](https://github.com/eightman999/kamimusuhi) の研究・実験履歴を保ったまま分離したものです。

[MIT License](./LICENSE) · [適用範囲](./LICENSING.md) · [第三者の権利表示](./THIRD_PARTY_NOTICES.md) · [Citation](./CITATION.cff)
