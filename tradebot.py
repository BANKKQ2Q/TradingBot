import os
import telebot
import yfinance as yf
import talib

# อ่าน BOT_TOKEN จาก Environment Variable
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("❌ BOT_TOKEN not found. กรุณาเซ็ต Environment Variable ก่อน")

bot = telebot.TeleBot(TOKEN)

def daytrade_strategy(symbol, capital, risk_percent):
    df = yf.download(symbol, period="5d", interval="5m")
    close = df["Close"]

    ema5 = talib.EMA(close, timeperiod=5)
    ema20 = talib.EMA(close, timeperiod=20)
    rsi = talib.RSI(close, timeperiod=14)

    current_price = close.iloc[-1]
    ema5_val = ema5.iloc[-1]
    ema20_val = ema20.iloc[-1]
    rsi_val = rsi.iloc[-1]

    if ema5_val > ema20_val and rsi_val < 70:
        signal = "📈 BUY"
    elif ema5_val < ema20_val and rsi_val > 30:
        signal = "📉 SELL"
    else:
        signal = "⏳ WAIT"

    stop_loss = current_price * 0.985
    take_profit = current_price * 1.03

    risk_money = capital * (risk_percent / 100)
    risk_per_share = current_price - stop_loss
    lot_size = int(risk_money / risk_per_share)
    used_money = lot_size * current_price

    return f"""
หุ้น: {symbol}
ราคาปัจจุบัน: {current_price:.2f}
EMA5: {ema5_val:.2f}
EMA20: {ema20_val:.2f}
RSI(14): {rsi_val:.2f}
สัญญาณ: {signal}

Stop Loss: {stop_loss:.2f}
Take Profit: {take_profit:.2f}

Lot ที่ควรซื้อ: {lot_size}
ใช้เงินประมาณ: {used_money:.2f}
ทุนที่คุณใส่: {capital}
Risk %: {risk_percent}
"""

@bot.message_handler(func=lambda msg: True)
def reply_stock(msg):
    try:
        parts = msg.text.strip().split()
        if len(parts) == 3:
            symbol = parts[0].upper()
            capital = float(parts[1])
            risk_percent = float(parts[2])
            result = daytrade_strategy(symbol, capital, risk_percent)
            bot.reply_to(msg, result)
        else:
            bot.reply_to(msg, "⚠️ ใช้รูปแบบ: <หุ้น> <ทุน> <%risk>\nเช่น: PTT.BK 50000 2")
    except Exception as e:
        bot.reply_to(msg, f"❌ Error: {e}")

print("Telegram Day Trade Bot Running...")
bot.infinity_polling()
