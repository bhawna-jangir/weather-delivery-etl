# Weather & Delivery Delay ETL Pipeline

A Python and MySQL ETL pipeline I built to track how local weather affects estimated delivery times across 5 cities. It pulls live weather data from an API, transforms it into a Star Schema in MySQL, and runs SQL queries to check delay patterns by city, weather type, and day of the week.

## Why I Built This
I wanted to practice building a complete data pipeline from scratch without relying on static CSV files—specifically focusing on dimensional modeling (Star Schema), keeping database loads duplicate-free, and writing analytical SQL on top of my own tables.

## How It Works
* *Extract (src/extract.py):* Pulls current temperature, humidity, rainfall, and weather conditions from the weather API using credentials stored in .env.
* *Transform (src/transform.py):* Cleans the raw JSON response, parses date details (day of week, weekend flag), and calculates estimated delivery delay minutes based on weather severity.
* *Load (src/load.py):* Inserts the cleaned records into MySQL (weather_db_etl). Uses a composite unique key on (city_id, date_id) so re-running the script on the same day won't create duplicate rows.
* *Orchestration (main.py):* Runs the extract, transform, and load steps together.
* *Analytics (sql/analytics.sql):* SQL queries joining the fact and dimension tables to compare average delays across cities, weather conditions, and weekdays vs. weekends.

## Database Schema (sql/schema.sql)
I used a Star Schema with one fact table and two dimension tables:
* *fact_weather_delays*: record_id (PK), city_id (FK), date_id (FK), temperature_c, humidity_pct, rain_mm, weather_condition, avg_delay_minutes, recorded_at
* *dim_city*: city_id (PK), city_name, latitude, longitude
* *dim_date*: date_id (PK), full_date, day_of_week, is_weekend, year_num

## Sample Findings
From my initial runs in MySQL Workbench:
* *Day-of-week trend:* Tuesday showed an average delivery delay of *7.51 minutes* across tracked cities.

## Folder Structure
text
weather-delivery-etl/
├── sql/
│   ├── schema.sql
│   └── analytics.sql
├── src/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── main.py
├── requirements.txt
└── .gitignore


## Running It Locally
1. Clone the repo and install dependencies:
   bash
   git clone https://github.com
   cd weather-delivery-etl
   pip install -r requirements.txt
   
2. Create a .env file in the root folder with your API key and MySQL details:
   env
   WEATHER_API_KEY=your_key
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=your_password
   DB_NAME=weather_db_etl
   
3. Run sql/schema.sql in MySQL Workbench to create the database and tables.
4. Run python main.py to populate the database, then execute sql/analytics.sql to see the query outputs.

## What I Plan to Add Next
* Schedule main.py to run automatically every day so the dataset grows over time.
* Add basic logging and error handling for API timeouts.
*