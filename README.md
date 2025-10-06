# ETL-Pipeline
Stock Data Pipeline
Gets stock prices and saves them to a database.
Setup
bash# Install libraries
pip install -r requirements.txt

# Get API key from here:
# https://www.alphavantage.co/support/#api-key

# Put your key in config.py:
API_KEY = ""

# Run it
python main.py
Files

config.py - Your API key goes here
extract.py - Gets data from internet
transform.py - Cleans the data
load.py - Saves to database
main.py - Runs everything
scheduler.py - Runs every day at 6pm

What we have

Raw data in raw_data/ folder
Database file stock_data.db

To change stocks
Edit config.py:
pythonSYMBOLS = ["AAPL", "GOOG", "MSFT"] 
Run daily
bashpython scheduler.py
Leave it running.
View data
Use DataGrip or any SQLite tool to open stock_data.db
