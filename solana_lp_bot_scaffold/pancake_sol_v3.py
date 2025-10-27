# PancakeSwap v3 on Solana — TX builders (STUBS)
from dataclasses import dataclass

@dataclass
class PositionConfig:
    lower_price: float
    upper_price: float
    slippage_bps: int

def build_collect_fees_tx(position_pubkey: str, owner_pubkey: str):
    # TODO: Build a real Transaction for collectFees
    return {"type": "collect_fees", "position": position_pubkey, "owner": owner_pubkey}

def build_increase_liquidity_tx(position_pubkey: str, owner_pubkey: str, amount_a: int, amount_b: int, cfg: PositionConfig):
    # TODO: Build a real Transaction (increaseLiquidity / re-add in range)
    return {
        "type": "increase_liquidity",
        "position": position_pubkey,
        "owner": owner_pubkey,
        "amount_a": amount_a,
        "amount_b": amount_b,
        "slippage_bps": cfg.slippage_bps,
    }
