import os, json, logging
from dotenv import load_dotenv
from solana.rpc.api import Client
from solana.keypair import Keypair
import base58

load_dotenv()

def get_logger(name: str) -> logging.Logger:
    lvl = os.getenv("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(level=lvl, format="%(asctime)s %(levelname)s %(message)s")
    return logging.getLogger(name)

def load_keypair_from_env() -> Keypair:
    sk = os.getenv("SECRET_KEY", "").strip()
    if not sk:
        raise RuntimeError("SECRET_KEY not set in .env")
    # try base58
    try:
        raw = base58.b58decode(sk)
        # If 64 bytes: ed25519 secret key; If 32: seed (derive)
        if len(raw) == 64:
            return Keypair.from_secret_key(raw)
        if len(raw) == 32:
            return Keypair.from_secret_key(raw + raw)  # simple fallback
    except Exception:
        pass
    # try json array
    try:
        arr = json.loads(sk)
        if isinstance(arr, list):
            return Keypair.from_secret_key(bytes(arr))
    except Exception:
        pass
    raise RuntimeError("SECRET_KEY must be base58 or JSON array")

def get_client() -> Client:
    url = os.getenv("RPC_URL", "https://api.mainnet-beta.solana.com")
    return Client(url)
