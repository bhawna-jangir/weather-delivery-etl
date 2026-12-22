import pandas as pd
def transform_weather_date(df: pd.DataFrame) -> pd.DataFrame:
    """cleans extracted weather data and adds dim_date attributes."""
    df= df.copy()

    # remove any duplicate city-date rows
    df.drop_duplicates(subset=["city_name","full_date"],inplace=True)

    #clean text and handle missing numeric values
    df["city_name"]=df["city_name"].str.strip().str.title()
    df["weather_condition"]= df["weather_condition"].fillna("unknown").str.strip().str.title()
    df["rain_mm"]=pd.to_numeric(df["rain_mm"],errors="coerce").fillna(0.0).round(2)
    df["temperature_c"]=pd.to_numeric(df["temperature_c"],errors="coerce").round(2)
    df["humidity_pct"]=pd.to_numeric(df["humidity_pct"],errors="coerce").fillna(0).astype(int)
    df["avg_delay_minutes"]=pd.to_numeric(df["avg_delay_minutes"],errors="coerce").round(2)

    # extract date dimension columns from full_date
    date_series =pd.to_datetime(df["full_date"])
    df["day_of_week"]=date_series.dt.day_name()
    df["is_weekend"]=date_series.dt.day_of_week.isin([5,6])
    df["month_num"]=date_series.dt.month
    df["year_num"]=date_series.dt.year

    # data quality validation check
    if (df["avg_delay_minutes"] < 0).any():
        raise ValueError("invalid Negative delay value detected.")

    print(f"transformed {len(df)} city records cleanly.")
    return df
if __name__=="__main__":
    from extract import extract_weather_data
    raw_df=extract_weather_data()
    clean_df=transform_weather_date(raw_df)
    print(clean_df[["city_name","full_date","day_of_week","is_weekend","rain_mm","avg_delay_minutes"]])

