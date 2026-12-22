import os
import mysql.connector
import pandas as pd
from dotenv import load_dotenv

# load database credentials from .env
load_dotenv()

def get_db_connection():
    """ creates and returns a mysql database connection."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST","localhost"),
        user=os.getenv("DB_USER","root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME","weather_db_etl"),
    )
def load_weather_data(df:pd.DataFrame):
    """loads transformed data into dim_city,dim_date and fact_weather_delays."""
    if df.empty:
        print("no records to load.")
        return

    conn=get_db_connection()
    cursor=conn.cursor()

    try:
        for _, row in df.iterrows():
            # insert or get city_id from dim_city
            cursor.execute(
                """
                INSERT INTO dim_city (city_name, latitude, longitude)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE city_id=LAST_INSERT_ID(city_id)
                """,
                (row["city_name"], float(row["latitude"]), float(row["longitude"])),
            )
            city_id = cursor.lastrowid

            # insert or get date_id from dim_date
            cursor.execute(
                """
                INSERT INTO dim_date (full_date, day_of_week, is_weekend,  year_num)
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE date_id=LAST_INSERT_ID(date_id)
                """,
                (
                    row["full_date"],
                    row["day_of_week"],
                    bool(row["is_weekend"]),
                    int(row["year_num"]),
                ),
            )
            date_id = cursor.lastrowid

            # upsert metrics into fact_weather_delays(idempotent)
            cursor.execute(
                """
                INSERT INTO fact_weather_delays (city_id, date_id, temperature_c, humidity_pct, rain_mm, weather_condition, avg_delay_minutes)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    temperature_c=VALUES(temperature_c),
                    humidity_pct=VALUES(humidity_pct),
                    rain_mm=VALUES(rain_mm),
                    weather_condition=VALUES(weather_condition),
                    avg_delay_minutes=VALUES(avg_delay_minutes),
                    recorded_at = CURRENT_TIMESTAMP
                """,
                (
                    city_id,
                    date_id,
                    float(row["temperature_c"]),
                    int(row["humidity_pct"]),
                    float(row["rain_mm"]),
                    row["weather_condition"],
                    float(row["avg_delay_minutes"]),
                ),
            )
        conn.commit()
        print(f"successfully loaded {len(df)} records into mysql star schema!.")
    except mysql.connector.Error as err:
        conn.rollback()
        print(f"database error: {err}")
        raise
    finally:
        cursor.close()
        conn.close()
if __name__=="__main__":
    from extract import extract_weather_data
    from transform import transform_weather_date

    raw_df=extract_weather_data()
    clean_df=transform_weather_date(raw_df)
    load_weather_data(clean_df)





    

