# 📈 Telegram Day Trade Bot

บอท Telegram สำหรับเทรดระยะสั้น (Day Trade)  
- ใช้ EMA5/EMA20 + RSI ในการให้สัญญาณซื้อ/ขาย  
- มี Stop Loss (-1.5%) และ Take Profit (+3%)  
- คำนวณ Lot ตามทุนและ %risk ที่ผู้ใช้ใส่  

## 🔧 วิธีติดตั้ง (Local)
```bash
pip install -r requirements.txt
python tradebot.py
```

## 🚀 Deploy บน Railway
1. Fork repo นี้ หรือ clone ไปที่ GitHub ของคุณ
2. เชื่อม GitHub Repo กับ Railway
3. ตั้งค่า Environment Variable:
   - BOT_TOKEN = ใส่ Telegram Bot Token
4. Railway จะรันบอทให้เองอัตโนมัติ

## 🔎 วิธีใช้งาน
ไปที่ Telegram แล้วพิมพ์:
```
<หุ้น> <ทุน> <%risk>
```
เช่น:
```
PTT.BK 50000 2
AAPL 10000 1.5
```
