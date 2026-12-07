import os
import json
import numpy as np
import pandas as pd
import requests
from datetime import datetime, timezone
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, brier_score_loss

# 1. Leer el dataset actualizado desde GitHub (si el repo es privado, guarda GITHUB_TOKEN en Kaggle Secrets)
from kaggle_secrets import UserSecretsClient
try:
    gh_token = UserSecretsClient().get_secret("GITHUB_TOKEN")
    headers = {"Authorization": f"token {gh_token}"}
except Exception:
    headers = {}

RAW_URL = "https://raw.githubusercontent.com/Hectorreynosoart/mtf-market-sync/main/data/kaggle_input.json"
resp = requests.get(RAW_URL, headers=headers, timeout=30)
resp.raise_for_status()
payload = resp.json()

# Especificaciones por activo para calcular objetivo >$5.00 USD @ 0.01L
ASSET_SPECS = {
    "XAU/USD": {"pip": 0.1, "pip_val_001": 0.10, "default_sl_pips": 35},
    "USOIL":   {"pip": 0.01, "pip_val_001": 0.10, "default_sl_pips": 30},
    "EUR/USD": {"pip": 0.0001, "pip_val_001": 0.10, "default_sl_pips": 25},
    "GBP/USD": {"pip": 0.0001, "pip_val_001": 0.10, "default_sl_pips": 30},
    "USD/JPY": {"pip": 0.01, "pip_val_001": 0.065, "default_sl_pips": 30},
    "USD/CHF": {"pip": 0.0001, "pip_val_001": 0.109, "default_sl_pips": 25},
    "BTC":     {"pip": 1.0, "pip_val_001": 0.01, "default_sl_pips": 350},
    "ETH":     {"pip": 0.1, "pip_val_001": 0.01, "default_sl_pips": 40},
    "NAS100":  {"pip": 1.0, "pip_val_001": 0.01, "default_sl_pips": 350},
}

def build_features_and_labels(candles_15m, spec, horizon=12):
    df = pd.DataFrame(candles_15m).sort_values("close_time").reset_index(drop=True)
    if len(df) < 80:
        return None, None

    close = df["close"].astype(float)
    high = df["high"].astype(float)
    low = df["low"].astype(float)
    vol = df["volume"].astype(float).replace(0, np.nan).ffill().fillna(1.0)

    # Features técnicas compatibles con los 7 motores y canal EMA 15/25
    ema15 = close.ewm(span=15, adjust=False).mean()
    ema25 = close.ewm(span=25, adjust=False).mean()
    ema50 = close.ewm(span=50, adjust=False).mean()
    tr = np.maximum(high - low, np.maximum(abs(high - close.shift(1)), abs(low - close.shift(1))))
    atr14 = tr.rolling(14).mean().bfill()

    feat = pd.DataFrame({
        "ret_1": close.pct_change(1),
        "ret_4": close.pct_change(4),
        "ema_cross": (ema15 - ema25) / (atr14 + 1e-9),
        "ema_trend": (ema25 - ema50) / (atr14 + 1e-9),
        "z_gauss": (close - close.rolling(20).mean()) / (close.rolling(20).std() + 1e-9),
        "vol_impulse": vol / (vol.rolling(20).mean() + 1e-9),
        "atr_rel": atr14 / (close + 1e-9),
    }).fillna(0)

    # Meta dinámica estricta >$5.00 USD @ 0.01L (con margen $5.50 USD)
    target_pips = max(10.0, 5.50 / spec["pip_val_001"])
    tp_dist = target_pips * spec["pip"]
    sl_dist = spec["default_sl_pips"] * spec["pip"]

    labels = np.zeros(len(df), dtype=int)
    valid_mask = np.zeros(len(df), dtype=bool)
    for i in range(50, len(df) - horizon):
        entry = close.iloc[i]
        fut_h = high.iloc[i+1:i+1+horizon].max()
        fut_l = low.iloc[i+1:i+1+horizon].min()
        hit_tp_buy = (fut_h - entry) >= tp_dist and (entry - fut_l) < sl_dist
        hit_tp_sell = (entry - fut_l) >= tp_dist and (fut_h - entry) < sl_dist
        labels[i] = 1 if (hit_tp_buy or hit_tp_sell) else 0
        valid_mask[i] = True

    return feat[valid_mask].reset_index(drop=True), labels[valid_mask]

assets_out = {}
acc_list, brier_list = [], []

for asset_name, tf_map in payload.get("assets", {}).items():
    spec = ASSET_SPECS.get(asset_name)
    candles_15m = tf_map.get("15m", [])
    if not spec or not candles_15m:
        continue

    X, y = build_features_and_labels(candles_15m, spec)
    if X is None or len(X) < 60 or len(np.unique(y)) < 2:
        continue

    # Validación Walk-Forward (75% pasado -> 25% futuro sin mezclar fechas)
    split = int(len(X) * 0.75)
    X_train, y_train = X.iloc[:split], y[:split]
    X_test, y_test = X.iloc[split:], y[split:]

    model = GradientBoostingClassifier(n_estimators=120, max_depth=3, learning_rate=0.05, random_state=42)
    model.fit(X_train, y_train)
    probs = model.predict_proba(X_test)[:, 1]
    preds = (probs >= 0.50).astype(int)

    acc = round(float(accuracy_score(y_test, preds) * 100), 2)
    brier = round(float(brier_score_loss(y_test, probs)), 4)
    imp = dict(zip(X.columns, model.feature_importances_))

    acc_list.append(acc)
    brier_list.append(brier)

    # Calibrar pesos sugeridos acotados [0.75, 1.35] según importancia walk-forward
    def scale_w(val):
        return round(float(np.clip(0.85 + val * 1.2, 0.75, 1.35)), 3)

    assets_out[asset_name] = {
        "metrics": {
            "sampleCount": int(len(X)),
            "accuracyPct": acc,
            "brierScore": brier,
            "winRatePct": acc,
        },
        "suggestedWeights": {
            "dual5x5WeightMult": scale_w(imp.get("ret_1", 0.15) + imp.get("ret_4", 0.15)),
            "sevenEnginesWeightMult": scale_w(imp.get("atr_rel", 0.15)),
            "volumeOrderFlowWeightMult": scale_w(imp.get("vol_impulse", 0.15)),
            "emaChannelWeightMult": scale_w(imp.get("ema_cross", 0.15) + imp.get("ema_trend", 0.15)),
            "mtfGlobalWeightMult": scale_w(imp.get("z_gauss", 0.15)),
        },
        "thresholds": {
            "minHybridScorePct": 52 if acc >= 55 else 58,
            "maxAbsorptionRisk": 80,
            "minGaussZScore": 0.70,
            "minVolumeImpulsePct": 24,
            "confidenceThresholdPct": 62 if acc >= 55 else 68,
            "maxDisplacementPips": 5,
            "minLockInTpUsdAt01Lot": 5,
        }
    }

final_json = {
    "schemaVersion": "2.0",
    "modelVersion": "kaggle-riemann-all9-lgbm-v2.2",
    "datasetTag": "all-9-assets-gue-spectral-walkforward",
    "trainedAtIso": datetime.now(timezone.utc).isoformat(),
    "targetAsset": "ALL",
    "supportedAssets": list(assets_out.keys()),
    "hardLocks": {
        "maxDisplacementPips": 5,
        "minLockInTpUsdAt01Lot": 5
    },
    "summaryMetrics": {
        "validatedAssets": len(assets_out),
        "meanAccuracyPct": round(float(np.mean(acc_list)), 2) if acc_list else 0.0,
        "meanBrierScore": round(float(np.mean(brier_list)), 4) if brier_list else 0.0,
    },
    "assets": assets_out
}

with open("kaggle_weights_v2.json", "w", encoding="utf-8") as f:
    json.dump(final_json, f, indent=2)

print(f"Entrenamiento completado para {len(assets_out)} activos -> kaggle_weights_v2.json")
