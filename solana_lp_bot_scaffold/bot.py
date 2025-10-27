import argparse, time, yaml
from utils import get_logger, load_keypair_from_env, get_client
from dex_price import PriceFeed
from pancake_sol_v3 import build_collect_fees_tx, build_increase_liquidity_tx, PositionConfig

log = get_logger("lp-bot")

def load_config(path: str = "config.yaml"):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def in_range(price: float, lo: float, hi: float) -> bool:
    return lo <= price <= hi

def pct_from_mid(price: float, lo: float, hi: float) -> float:
    mid = (lo + hi) / 2.0
    return abs(price - mid) / mid * 100.0

def main(dry_run: bool = False):
    cfg = load_config()
    if dry_run or cfg.get("dry_run", False):
        log.info("DRY-RUN mode: no transactions will be sent.")

    kp = load_keypair_from_env()
    client = get_client()
    log.info(f"Using RPC: {client.endpoint_uri}")
    log.info(f"Wallet: {kp.public_key}")

    pair = cfg.get("pair", "SOL/USDC")
    lo = float(cfg["lower_price"])
    hi = float(cfg["upper_price"])
    harvest_thr = float(cfg["harvest_usd_threshold"])
    rebalance_trigger_pct = float(cfg["rebalance_trigger_pct"])
    slippage_bps = int(cfg["slippage_bps"])
    poll_sec = int(cfg.get("poll_sec", 20))

    price_feed = PriceFeed(pair=pair)

    # Placeholder: position account address (replace with your position)
    position_pubkey = "PUT_YOUR_POSITION_PUBKEY"
    owner_pubkey = str(kp.public_key)

    tx_cfg = PositionConfig(lower_price=lo, upper_price=hi, slippage_bps=slippage_bps)

    while True:
        try:
            price = price_feed.get_price()
            pending_fees = price_feed.estimate_pending_fees_usd()

            log.info(f"Price={price:.4f} {pair} | PendingFees≈${pending_fees:.2f} | Range=[{lo:.4f}, {hi:.4f}]")

            # 1) Harvest condition
            if pending_fees >= harvest_thr:
                tx = build_collect_fees_tx(position_pubkey, owner_pubkey)
                if dry_run or cfg.get("dry_run", False):
                    log.info(f"[DRY] Would collect fees: {tx}")
                else:
                    # TODO: sign + send transaction
                    log.info(f"Collecting fees... (TX build stub)")

            # 2) Rebalance condition (price drift from mid)
            drift_pct = pct_from_mid(price, lo, hi)
            if drift_pct >= rebalance_trigger_pct:
                # Example: naive increase-liquidity call (re-deploy profits) — STUB
                amount_a = 0  # set per your assets (SOL)
                amount_b = 0  # set per your assets (USDC)
                tx2 = build_increase_liquidity_tx(position_pubkey, owner_pubkey, amount_a, amount_b, tx_cfg)
                if dry_run or cfg.get("dry_run", False):
                    log.info(f"[DRY] Would increase liquidity (rebalance): {tx2}")
                else:
                    # TODO: sign + send transaction
                    log.info(f"Rebalancing... (TX build stub)")

            time.sleep(poll_sec)

        except KeyboardInterrupt:
            log.warning("Interrupted by user.")
            break
        except Exception as e:
            log.exception(f"Loop error: {e}")
            time.sleep(poll_sec)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Do not send transactions.")
    args = parser.parse_args()
    main(dry_run=args.dry_run)
