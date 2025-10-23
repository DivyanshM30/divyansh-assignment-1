# 💹 Simplified Binance Futures (USDT-M) Trading Bot

A simplified automated trading bot built in **Python**, designed for the **Binance Futures Testnet (USDT-M)**.  
It allows users to place **Market**, **Limit**, and **Stop-Limit** orders directly via command line, with optional **TWAP (Time-Weighted Average Price)** strategy support.

> ⚠️ This bot operates only on the **Binance Testnet**. No real funds are used.

---

## 🧭 Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Project Structure](#project-structure)
4. [Installation Guide](#installation-guide)
5. [API Setup (Binance Testnet)](#api-setup-binance-testnet)
6. [Configuration](#configuration)
7. [Usage Examples](#usage-examples)
8. [Order Types Supported](#order-types-supported)
9. [Logging and Error Handling](#logging-and-error-handling)
10. [TWAP (Bonus Feature)](#twap-bonus-feature)
11. [Example CLI Sessions](#example-cli-sessions)
12. [Sample Log Output](#sample-log-output)
13. [Submission Instructions](#submission-instructions)
14. [Future Enhancements](#future-enhancements)
15. [License](#license)

---

## 🧠 Overview

This project fulfills the **“Simplified Trading Bot”** assignment for the *Junior Python Developer – Crypto Trading Bot* role.

It connects to the **Binance Futures Testnet** using the official [python-binance](https://github.com/sammchardy/python-binance) library and demonstrates:
- authenticated API interaction,
- placing various order types,
- validating input and symbol information,
- structured logging of API calls and errors.

The bot is modular, reusable, and easy to extend for advanced order types or strategies.

---

## ✨ Features

| Feature | Description |
|----------|--------------|
| **Market Order** | Buy/sell instantly at current market price. |
| **Limit Order** | Set a desired entry or exit price. |
| **Stop-Limit Order** | Trigger order execution when stop price is reached. |
| **TWAP Strategy (Bonus)** | Splits a large order into smaller timed slices to average entry. |
| **CLI Interface** | Simple command-line tool with argument validation. |
| **Logging** | API requests, responses, and errors are logged to `bot.log`. |
| **Error Handling** | Handles exceptions and provides informative messages. |
| **Testnet Safe** | Works only on `https://testnet.binancefuture.com`. |

---

## 🗂 Project Structure

```
divyansh_binance_bot/
│
├── src/
│   ├── bot.py           # Core bot logic and Binance API interactions
│   └── cli.py           # CLI interface for user interaction
│
├── .env.example         # Example for storing API credentials
├── bot.log              # Sample log output (generated during runtime)
├── requirements.txt     # Required Python libraries
├── README.md            # Documentation (this file)
└── LICENSE              # MIT License
```

---

## ⚙️ Installation Guide

### 1️⃣ Clone or extract the project
If you downloaded a ZIP:
```bash
unzip divyansh_binance_bot.zip
cd divyansh_binance_bot
```

### 2️⃣ Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# or
source venv/bin/activate       # macOS/Linux
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

---

## 🔐 API Setup (Binance Testnet)

1. Go to: **[https://testnet.binancefuture.com](https://testnet.binancefuture.com)**
2. Create an account (or log in).
3. Navigate to **API Management** → **Create API Key**
4. Enable **Trading** permission.
5. Copy both the **API Key** and **Secret Key**.

⚠️ Use *only* testnet keys (mainnet keys will not work).

---

## ⚙️ Configuration

Rename `.env.example` to `.env` and add your credentials:

```ini
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

You can also pass them via command-line arguments (`--api-key`, `--api-secret`).

---

## 🚀 Usage Examples

### 📈 1. Market Order
Buy 0.001 BTCUSDT instantly at market price:
```bash
python src/cli.py market --symbol BTCUSDT --side BUY --quantity 0.001
```

### 📉 2. Limit Order
Sell 0.001 BTCUSDT at $100,000:
```bash
python src/cli.py limit --symbol BTCUSDT --side SELL --quantity 0.001 --price 100000
```

### ⏳ 3. Stop-Limit Order
Trigger a sell when BTC hits $59,000 and execute at $58,950:
```bash
python src/cli.py stop-limit --symbol BTCUSDT --side SELL --quantity 0.001 --stop-price 59000 --limit-price 58950
```

### 🧩 4. TWAP Order (Bonus)
Split a 0.005 BTC order into 5 smaller ones every 15 seconds:
```bash
python src/cli.py twap --symbol BTCUSDT --side BUY --quantity 0.005 --slices 5 --interval 15
```

---

## 💬 Order Types Supported

| Type | Command | Description |
|------|----------|-------------|
| Market | `market` | Executes instantly at current market price |
| Limit | `limit` | Executes at the specified price or better |
| Stop-Limit | `stop-limit` | Triggers a limit order once stop price is hit |
| TWAP | `twap` | Splits one large order into multiple smaller market orders |

---

## 🧾 Logging and Error Handling

- All actions are logged to `bot.log`
- Includes:
  - Timestamp
  - Order type
  - Symbol, side, and quantity
  - API responses or exceptions

**Example:**
```
2025-10-23 22:00:00,123 INFO binance_bot - Placing MARKET order: BTCUSDT BUY 0.001
2025-10-23 22:00:00,456 INFO binance_bot - Order response: {'orderId': 12345678, 'symbol': 'BTCUSDT', 'status': 'FILLED'}
```

If an error occurs (e.g., invalid symbol, API rate limit, balance error), it’s recorded with full traceback in the same log file.

---

## 🕒 TWAP (Bonus Feature)

**TWAP (Time Weighted Average Price)** divides a large trade into smaller equal parts, placed at fixed time intervals, reducing price slippage.

Example:
```bash
python src/cli.py twap --symbol BTCUSDT --side BUY --quantity 0.01 --slices 5 --interval 20
```

This places 5 market orders of 0.002 BTC each, 20 seconds apart.

---

## 🧪 Example CLI Sessions

```
> python src/cli.py market --symbol BTCUSDT --side BUY --quantity 0.001
Market order response: {'orderId': 21588654, 'symbol': 'BTCUSDT', 'status': 'FILLED'}

> python src/cli.py limit --symbol BTCUSDT --side SELL --quantity 0.001 --price 65000
Limit order response: {'orderId': 21588700, 'status': 'NEW', 'price': '65000.00'}
```

---

## 📊 Sample Log Output

```
2025-10-23 22:10:00,001 INFO binance_bot - Placing MARKET order: BTCUSDT BUY 0.001
2025-10-23 22:10:00,317 INFO binance_bot - Order response: {'orderId': 21588654, 'symbol': 'BTCUSDT', 'status': 'FILLED'}
2025-10-23 22:11:00,002 INFO binance_bot - Placing LIMIT order: BTCUSDT SELL 0.001 @ 65000
2025-10-23 22:11:00,210 INFO binance_bot - Order response: {'orderId': 21588700, 'status': 'NEW'}
```


---

## 🔧 Future Enhancements

- Add **OCO** (One Cancels the Other) orders  
- Add **WebSocket** real-time trade updates  
- Add **Grid / DCA strategies**  
- Add **Flask web dashboard** for monitoring and execution  
- Implement **position tracking & PnL reporting**

---

## 🧾 License

This project is licensed under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Divyansh Mishra**  
B.Tech CSE | Software Developer | Web3 & Trading Systems Enthusiast  
📧 Contact: [divyanshm.code@gmail.com]  
🌐 GitHub: [https://github.com/DivyanshM30](https://github.com/DivyanshM30)

---

## 🏁 End Notes

This project demonstrates:
- Strong understanding of Python and REST APIs  
- Integration of external SDKs (`python-binance`)  
- Structured software design (modular classes + CLI)  
- Clean logging and error handling practices  

It serves as a foundational trading system ready to be expanded into a production-grade crypto trading bot.
