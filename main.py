import logging
from src.extract import extract_weather_data
from src.transform import transform_weather_date
from src.load import load_weather_data

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s -%(levelname)s -%(message)s",
)

def run_pipeline():
    """orchestrates the end-to-end weather and delivery delay etl pipeline."""
    logging.info("starting weather and delivery delay etl pipeline..")
    raw_df=extract_weather_data()
    clean_df=transform_weather_date(raw_df)
    load_weather_data(clean_df)
    logging.info("etl pipeline finished successfully.")
    

if __name__ =="__main__":
    run_pipeline()       