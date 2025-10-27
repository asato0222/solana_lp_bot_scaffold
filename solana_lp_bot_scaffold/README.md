# Solana LP Auto-Harvest & (Re)Deploy — Scaffold

> Minimal, production-minded template to **monitor**, **auto-harvest fees**, and **(optionally) re-deploy liquidity** for a CLMM (concentrated liquidity) LP on Solana (e.g., PancakeSwap v3 on Solana).  
> 実運用前に小額・テストで確認してください。**自己責任**でお願いします。

## できること（現状）
- 価格監視（外部API or 自前価格）
- レンジ外/閾値を満たしたら **Harvest（手数料回収）** を実行（※TXビルドは stub — 実SDKに差し替え）
- 任意で **Increase Liquidity（再設置/複利投入）** の呼び出し（※TXビルドは stub）
- 安全な設定・ロギング・ドライラン（送信しないモード）

> **重要**: PancakeSwap v3 on Solana の公式/OSS SDK が整備され次第、`pancake_sol_v3.py` の `build_*` 関数を差し替えるだけで実行可能になります。今は **トランザクション生成はダミー** です。

## 構成
```
solana_lp_bot_scaffold/
├─ README.md
├─ requirements.txt
├─ .env.example
├─ config.yaml
├─ bot.py
├─ dex_price.py
├─ pancake_sol_v3.py   # TXビルドのスタブ（後で実SDKに置換）
└─ utils.py
```

## 使い方（クイック）
1) 依存を入れる
```
python -m venv .venv
source .venv/bin/activate  # Windowsは .venv\Scripts\activate
pip install -r requirements.txt
```
2) 設定を作る  
`.env.example` を `.env` にコピーして、秘密鍵（base58 or JSON array）とRPC URLを入れる。  
`config.yaml` でレンジや閾値（HARVEST_USD_THRESHOLD 等）を調整。

3) 走らせる（ドライラン）
```
python bot.py --dry-run
```
4) 実送信
```
python bot.py
```

## 主要設定
- `.env`
  - `RPC_URL`：Solana RPC エンドポイント
  - `SECRET_KEY`：ウォレット秘密鍵（base58 or JSON配列）
- `config.yaml`
  - `pair`: `"SOL/USDC"` など
  - `lower_price`, `upper_price`: レンジ
  - `harvest_usd_threshold`: ハーベスト発動閾値
  - `rebalance_trigger_pct`: 価格が中心からどれだけズレたら再設置するか（%）
  - `slippage_bps`: スリッページ許容（ベーシスポイント）
  - `dry_run`: 送信しないでプリントのみ
  - `poll_sec`: 監視間隔（秒）

## 価格フィード
`dex_price.py` に価格取得ロジックをまとめています。デフォルトは **ダミー** 実装（固定値）。
- 実運用では Jupiter, DexScreener, 取引所WebSocket などに差し替えてください。

## トランザクション生成
`pancake_sol_v3.py` が **すべてスタブ** です：
- `build_collect_fees_tx(...)`
- `build_increase_liquidity_tx(...)`

PancakeSwap v3 on Solana の正式SDK/IDLが出たら、該当関数でTXビルドしてください。

## 安全策
- **dry-run** で必ず挙動確認
- 少額でテスト → ログを追う → 閾値/レンジ/スリッページを調整
- 秘密鍵は `.env` 経由。**絶対にコミットしない**

---

MIT License © 2025
