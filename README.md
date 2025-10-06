# ETL-Pipeline
# 🧠 ETL Pipeline – Stock Data

Simple ETL pipeline that fetches stock prices from Alpha Vantage, cleans them, and saves to a local SQLite database.

---

## ⚙️ Setup

```bash
pip install -r requirements.txt
```

Get your free API key from [Alpha Vantage](https://www.alphavantage.co/support/#api-key) and add it in `config.py`:
```python
API_KEY = "your_api_key_here"
```

---

## ▶️ Run

```bash
python main.py
```

To run daily at 6 PM:
```bash
python scheduler.py
```

---

## 📁 Files

| File | Description |
|------|--------------|
| config.py | API key and symbols |
| extract.py | Fetches raw data |
| transform.py | Cleans and formats |
| load.py | Saves to database |
| main.py | Runs the pipeline |
| scheduler.py | Automates daily run |

---

## 💾 Data

- Raw files: `raw_data/`  
- Database: `stock_data.db` (SQLite)

View it with **DataGrip** or any SQLite viewer.

---

## 🔧 Change Stocks

Edit in `config.py`:
```python
SYMBOLS = ["AAPL", "GOOG", "MSFT"]
```
