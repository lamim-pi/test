#!/usr/bin/env python3
"""
PEPE Bot — TEST MODE
Real API ছাড়াই test করো।
Fake price simulate করবে এবং target hit হলে sell দেখাবে।
"""

import time
import random
from datetime import datetime

# ==========================================
# ⚙️  Test Settings
# ==========================================

SELL_PRICE   = 0.0000074    # Target sell price
CHECK_EVERY  = 3            # প্রতি ৩ সেকেন্ডে check (test এ দ্রুত)
FAKE_BALANCE = 5900000      # ধরো এতটুকু PEPE আছে

# ==========================================

# Fake price — ধীরে ধীরে বাড়বে target এর দিকে
fake_price = 0.0000033

def log(msg):
    now = datetime.now().strftime("%H:%M:%S")
    print(f"[{now}] {msg}")

def get_fake_price():
    """Fake price — randomly একটু ওঠানামা করবে, ধীরে বাড়বে"""
    global fake_price
    # ছোট random change
    change = random.uniform(-0.000000020, 0.000000035)
    fake_price += change
    fake_price = max(fake_price, 0.0000025)  # এর নিচে যাবে না
    return fake_price

def fake_sell(quantity, price):
    """Fake sell — real order না, শুধু দেখাবে"""
    total_usdt = quantity * price
    log(f"🟢 [FAKE SELL] {quantity:,.0f} PEPE @ ${price:.10f}")
    log(f"💵 মোট পাবে: ${total_usdt:.4f} USDT")
    return {"status": "FILLED", "quantity": quantity, "price": price}

def main():
    log("=" * 50)
    log("🐸 PEPE Bot — TEST MODE চালু")
    log(f"🎯 Target Price : ${SELL_PRICE:.10f}")
    log(f"💰 Fake Balance : {FAKE_BALANCE:,} PEPE")
    log(f"⏱  Check প্রতি : {CHECK_EVERY} সেকেন্ডে")
    log("=" * 50)
    log("⚠️  এটা TEST — কোনো real order হবে না!")
    log("=" * 50)

    check_count = 0

    while True:
        check_count += 1
        price = get_fake_price()

        diff_percent = ((SELL_PRICE - price) / price) * 100

        if price >= SELL_PRICE:
            log(f"🚀 [{check_count}] দাম: ${price:.10f} ← TARGET HIT!")
            log("-" * 50)
            result = fake_sell(FAKE_BALANCE, price)
            log(f"✅ Sell সফল! Status: {result['status']}")
            log("🎉 Bot সফলভাবে কাজ করেছে! Test পাস! ✅")
            break
        else:
            status = "📈" if diff_percent < 5 else "⏳"
            log(f"{status} [{check_count}] দাম: ${price:.10f} | Target থেকে {diff_percent:.1f}% দূরে")

        time.sleep(CHECK_EVERY)

if __name__ == "__main__":
    main()
