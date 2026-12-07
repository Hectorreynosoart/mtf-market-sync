import os
import json
import numpy as np
import pandas as pd
import requests
from datetime import datetime, timezone
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, brier_score_loss

try:
    from kaggle_secrets import UserSecretsClient
    gh_token = UserSecretsClient().get_secret("GITHUB_TOKEN")
    headers = {"Authorization": f"token {gh_token}"}
except Exception:
    headers = {}

RAW_URL = "https://raw.githubusercontent.com/Hectorreynosoart/mtf-market-sync/main/data/kaggle_input.json"
resp = requests.get(RAW_URL, headers=headers, timeout=30)
resp.raise_for_status()
payload = resp.json()

# Mapeo de nombres de entrada hacia los 9 símbolos canónicos exigidos por la terminal
SYMBOL_MAP = {
    "XAU/USD": "XAUUSD", "XAUUSD": "XAUUSD",
    "BTC": "BTCUSD", "BTC/USD": "BTCUSD", "BTCUSD": "BTCUSD",
    "ETH": "ETHUSD", "ETH/USD": "ETHUSD", "ETHUSD": "ETHUSD",
    "NAS100": "NAS100",
    "USOIL": "USOIL",
    "EUR/USD": "EURUSD", "EURUSD": "EURUSD",
    "GBP/USD": "GBPUSD", "GBPUSD": "GBPUSD",
    "USD/JPY": "USDJPY", "USDJPY": "USDJPY",
    "USD/CHF": "USDCHF", "USDCHF": "USDCHF",
}

CANONICAL_ORDER = [
    "XAUUSD", "BTCUSD", "ETHUSD", "NAS100",
    "USOIL", "EURUSD", "GBPUSD", "USDJPY", "USDCHF"
]

ASSET_SPECS = {
    "XAUUSD": {"pip": 0.1, "pip_val_001": 0.10, "default_sl_pips": 35},
    "BTCUSD": {"pip": 1.0, "pip_val_001": 0.01, "default_sl_pips": 350},
    "ETHUSD": {"pip": 0.1, "pip_val_001": 0.01, "default_sl_pips": 40},
    "NAS100": {"pip": 1.0, "pip_val_001": 0.01, "default_sl_pips": 350},
    "USOIL": {"pip": 0.01, "pip_val_001": 0.10, "default_sl_pips": 30},
    "EURUSD": {"pip": 0.0001, "pip_val_001": 0.10, "default_sl_pips": 25},
    "GBPUSD": {"pip": 0.0001, "pip_val_001": 0.10, "default_sl_pips": 30},
    "USDJPY": {"pip": 0.01, "pip_val_001": 0.065, "default_sl_pips": 30},
    "USDCHF": {"pip": 0.0001, "pip_val_001": 0.109, "default_sl_pips": 25},
}

raw_assets = payload.get("assets", {})
normalized_candles = {}
for raw_sym, data_obj in raw_assets.items():
    canon = SYMBOL_MAP.get(raw_sym)
    if canon:
        candles = data_obj if isinstance(data_obj, list) else data_obj.get("candles", data_obj.get("1h", []))
        normalized_candles[canon] = candles

def build_features(df, spec):
    df = df.copy()
    for col in ["open", "high", "low", "close"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["volume"] = pd.to_numeric(df.get("volume", 1.0), errors="coerce").fillna(1.0)
    df = df.dropna(subset=["open", "high", "low", "close"]).reset_index(drop=True)

    df["ret1"] = df["close"].pct_change(1).fillna(0)
    df["ret3"] = df["close"].pct_change(3).fillna(0)
    df["ema15"] = df["close"].ewm(span=15, adjust=False).mean()
    df["ema25"] = df["close"].ewm(span=25, adjust=False).mean()
    df["ema_spread"] = (df["ema15"] - df["ema25"]) / (df["close"] + 1e-9)
    df["range_pct"] = (df["high"] - df["low"]) / (df["close"] + 1e-9)
    df["vol_ratio"] = df["volume"] / (df["volume"].rolling(20, min_periods=1).mean() + 1e-9)

    min_tp_pips = max(spec["default_sl_pips"], (5.05 / spec["pip_val_001"]))
    target_move = min_tp_pips * spec["pip"]
    future_max = df["high"].shift(-1).rolling(6, min_periods=1).max().shift(-5)
