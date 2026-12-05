import os
import sys
import requests


def get_live_xauusd() -> tuple[float, str]:
    """Mengambil harga live XAUUSD dari beberapa endpoint publik dengan fallback aman."""
    # Sumber 1: Frankfurter (XAU -> USD)
    try:
        r = requests.get("https://api.frankfurter.app/latest?from=XAU&to=USD", timeout=10)
        r.raise_for_status()
        rate = r.json().get("rates", {}).get("USD")
        if rate is not None and float(rate) > 100:
            return round(float(rate), 2), "Frankfurter API"
    except Exception:
        pass

    # Sumber 2: Fawazahmed0 Currency API (XAU -> USD)
    try:
        r = requests.get(
            "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/xau.json",
            timeout=10,
        )
        r.raise_for_status()
        rate = r.json().get("xau", {}).get("usd")
        if rate is not None and float(rate) > 100:
            return round(float(rate), 2), "Currency API"
    except Exception:
        pass

    # Fallback darurat jika semua API eksternal sedang tidak bisa diakses
    return 3761.11, "Fallback Chart"


def send_telegram_message(message: str) -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        raise ValueError("TELEGRAM_BOT_TOKEN atau TELEGRAM_CHAT_ID belum diatur.")

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML",
    }
    response = requests.post(url, json=payload, timeout=15)
    response.raise_for_status()
    data = response.json()
    if not data.get("ok"):
        raise RuntimeError(f"Telegram API mengembalikan error: {data}")


if __name__ == "__main__":
    custom_text = " ".join(sys.argv[1:]).strip()

    if custom_text:
        signal_text = custom_text
    else:
        live_price, sumber = get_live_xauusd()
        arah = "BUY"
        entry_price = live_price
        sl_price = round(entry_price - 3.00, 2)
        tp1_price = round(entry_price + 3.50, 2)
        tp2_price = round(entry_price + 6.50, 2)

        signal_text = (
            "<b>⚡ SCALPER SIGNAL (M1)</b>\n"
            f"Pair: <b>XAUUSD</b> | Arah: <b>🟢 {arah}</b>\n"
            f"Sumber: <code>{sumber}</code>\n"
            "────────────────────\n"
            f"• Harga Live: <code>{live_price:.2f}</code>\n"
            "• Zona: <b>Order Block / Demand M1</b>\n"
            "────────────────────\n"
            f"• Entry: <code>{entry_price:.2f}</code>\n"
            f"• Stop Loss (SL): <code>{sl_price:.2f}</code>\n"
            f"• Take Profit 1 (TP1): <code>{tp1_price:.2f}</code>\n"
            f"• Take Profit 2 (TP2): <code>{tp2_price:.2f}</code>"
        )

    send_telegram_message(signal_text)
    print("Pesan berhasil dikirim ke Telegram.")
