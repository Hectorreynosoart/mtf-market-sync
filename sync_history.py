import os
import json
import time
import requests
import yfinance as yf
import pandas as pd
from datetime import datetime, timezone

SUPABASE_URL = os.environ.get("VITE_SUPABASE_URL", "").strip().rstrip("/")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
SUPABASE_FEEDBACK_URL = (
    os.environ.get("SUPABASE_FEEDBACK_URL")
    or os.environ.get("SUPABASE_URL")
    or ""
).strip().rstrip("/")
SUPABASE_ANON_KEY = os.environ.get("SUPABASE_ANON_KEY", "").strip()
UPSTASH_URL = os.environ.get("VITE_UPSTASH_REDIS_REST_URL", "").strip().rstrip("/")
UPSTASH_TOKEN = os.environ.get("UPSTASH_REDIS_REST_TOKEN", "").strip()

# Mapeo de los 9 activos de tu terminal a símbolos de Yahoo Finance
ASSETS = {
    "XAU/USD": "GC=F",
    "USOIL": "CL=F",
    "EUR/USD": "EURUSD=X",
    "GBP/USD": "GBPUSD=X",
    "USD/JPY": "JPY=X",
    "USD/CHF": "CHF=X",
    "BTC": "BTC-USD",
    "ETH": "ETH-USD",
    "NAS100": "NQ=F",
}

# 5 temporalidades estándar (intervalo yfinance, periodo de descarga, etiqueta en DB/Redis)
TIMEFRAMES = [
    ("15m", "15d", "15m"),
    ("1h", "60d", "1h"),
    ("4h", "120d", "4h"),
    ("1d", "2y", "1D"),
    ("1wk", "5y", "1W"),
]


def fetch_closed_candles(yf_symbol: str, interval: str, period: str) -> list[dict]:
    df = yf.download(
        tickers=yf_symbol,
        interval=interval,
        period=period,
        progress=False,
        auto_adjust=False,
    )
    if df is None or df.empty:
        return []

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.dropna(subset=["Open", "High", "Low", "Close"])
    if len(df) < 2:
        return []

    # Excluir la última fila porque suele ser la vela viva en formación (0% repintado)
    df_closed = df.iloc[:-1].tail(500)

    candles = []
    for ts, row in df_closed.iterrows():
        dt = ts.to_pydatetime()
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        else:
            dt = dt.astimezone(timezone.utc)

        candles.append({
            "close_time": int(dt.timestamp() * 1000),
            "iso_time": dt.isoformat(),
            "open": round(float(row["Open"]), 6),
            "high": round(float(row["High"]), 6),
            "low": round(float(row["Low"]), 6),
            "close": round(float(row["Close"]), 6),
            "volume": round(float(row.get("Volume", 0) or 0), 2),
        })
    return candles


def fetch_closed_trades_from_supabase() -> list[dict]:
    if not SUPABASE_FEEDBACK_URL or not SUPABASE_ANON_KEY:
        print("Supabase feedback: omitido (faltan SUPABASE_FEEDBACK_URL o SUPABASE_ANON_KEY).")
        return []

    endpoint = f"{SUPABASE_FEEDBACK_URL}/rest/v1/trade_feedback?select=*&order=closed_at.desc&limit=500"
    headers = {
        "apikey": SUPABASE_ANON_KEY,
        "Authorization": f"Bearer {SUPABASE_ANON_KEY}",
        "Accept": "application/json",
    }
    try:
        resp = requests.get(endpoint, headers=headers, timeout=15)
        if resp.status_code not in (200, 206):
            print(f"[Supabase feedback] Aviso ({resp.status_code}): {resp.text[:250]}")
            return []
        data = resp.json()
        if isinstance(data, list):
            print(f"Supabase feedback: {len(data)} operaciones cerradas cargadas.")
            return data
        return []
    except Exception as exc:
        print(f"[Supabase feedback] Aviso al leer trade_feedback: {exc}")
        return []


def push_to_upstash(pipeline_commands: list[list]):
    if not UPSTASH_URL or not UPSTASH_TOKEN or not pipeline_commands:
        print("Upstash: omitido (faltan credenciales o comandos vacíos).")
        return

    resp = requests.post(
        f"{UPSTASH_URL}/pipeline",
        headers={
            "Authorization": f"Bearer {UPSTASH_TOKEN}",
            "Content-Type": "application/json",
        },
        json=pipeline_commands,
        timeout=30,
    )
    resp.raise_for_status()
    print(f"Upstash Redis: pipeline completado ({len(pipeline_commands)} claves actualizadas).")


def push_to_supabase(rows: list[dict]):
    if not SUPABASE_URL or not SUPABASE_KEY or not rows:
        print("Supabase: omitido (faltan credenciales o filas vacías).")
        return

    endpoint = f"{SUPABASE_URL}/rest/v1/historical_candles?on_conflict=asset,timeframe,close_time"
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "resolution=merge-duplicates,return=minimal",
    }

    batch_size = 500
    for i in range(0, len(rows), batch_size):
        batch = rows[i : i + batch_size]
        resp = requests.post(endpoint, headers=headers, json=batch, timeout=30)
        if resp.status_code not in (200, 201, 204):
            print(f"Supabase aviso ({resp.status_code}): {resp.text[:300]}")
            resp.raise_for_status()

    print(f"Supabase: upsert completado ({len(rows)} velas cerradas sincronizadas).")


def main():
    print(f"[{datetime.now(timezone.utc).isoformat()}] Iniciando sincronización histórica 9 activos x 5 TF...")
    upstash_pipeline = []
    supabase_rows = []
    kaggle_assets = {}

    for asset_name, yf_symbol in ASSETS.items():
        for yf_interval, yf_period, tf_label in TIMEFRAMES:
            try:
                candles = fetch_closed_candles(yf_symbol, yf_interval, yf_period)
                if not candles:
                    print(f"  - {asset_name} [{tf_label}]: sin velas devueltas.")
                    continue

                # Acumular dataset estructurado para Kaggle
                kaggle_assets.setdefault(asset_name, {})[tf_label] = candles

                # Hot Cache 0-Hop para Upstash Redis (últimas 500 velas cerradas)
                redis_key = f"mtf:candles:{asset_name}:{tf_label}"
                upstash_pipeline.append(["SET", redis_key, json.dumps(candles)])

                # Archivo histórico profundo para Supabase
                for c in candles:
                    supabase_rows.append({
                        "asset": asset_name,
                        "timeframe": tf_label,
                        "close_time": c["close_time"],
                        "open": c["open"],
                        "high": c["high"],
                        "low": c["low"],
                        "close": c["close"],
                        "volume": c["volume"],
                    })

                print(f"  ✓ {asset_name} [{tf_label}]: {len(candles)} velas cerradas listas.")
                time.sleep(0.25)
            except Exception as exc:
                print(f"  ✗ Error en {asset_name} [{tf_label}]: {exc}")

    closed_trades = fetch_closed_trades_from_supabase()

    # Exportar archivo JSON fijo en el repositorio para Kaggle
    os.makedirs("data", exist_ok=True)
    kaggle_payload = {
        "schemaVersion": "2.0",
        "datasetTag": "all-9-assets-gue-spectral-walkforward",
        "generatedAtIso": datetime.now(timezone.utc).isoformat(),
        "assets": kaggle_assets,
        "closedTrades": closed_trades,
    }
    with open("data/kaggle_input.json", "w", encoding="utf-8") as f:
        json.dump(kaggle_payload, f)
    print("Archivo data/kaggle_input.json generado para Kaggle.")

    push_to_upstash(upstash_pipeline)
    push_to_supabase(supabase_rows)
    print("Sincronización finalizada correctamente.")


if __name__ == "__main__":
    main()
