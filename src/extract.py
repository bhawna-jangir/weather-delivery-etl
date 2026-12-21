import random
from datetime import datetime
import requests
import pandas as pd

# TARGET CITIES MATCHING YOUR DIM_CITY SCHEMA

CITIES=[
    {"city_name": "bengaluru", "latitude": 12.9716, "longitude": 77.5946},
    {"city_name": "mumbai", "latitude": 19.0760, "longitude": 72.8777},
    {"city_name": "delhi", "latitude": 28.7041, "longitude": 77.1025},
    {"city_name": "hyderabad", "latitude": 17.3850, "longitude": 78.4867},
    {"city_name": "chennai", "latitude": 13.0827, "longitude": 80.2707},
     ]

def get_weather_description(code:int) -> str:
    """ maps open-meteo wmo weather codes to readable text."""
    if code ==0:
        return "clear sky"
    elif code in(1,2,3):
        return  "partly cloudy"
    elif code in(45,48):
        return "fog"
    elif code in(51,53,55,61,63,65,80,81,82):
        return "rain"
    elif code in(95,96,99):
        return "thunderstorm"
    return "other"

def extract_weather_data() -> pd.DataFrame:
    """extracts current weather data from open-meteo api for each city."""
    records=[]
    today_str = datetime.now().strftime("%Y-%m-%d")

    for city in CITIES:
        url=(
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={city['latitude']}&longitude={city['longitude']}"
            f"&current=temperature_2m,relative_humidity_2m,rain,weather_code"
            
        )
        response=requests.get(url,timeout=10)
        response.raise_for_status()
        current=response.json()["current"]

        rain_mm=float(current.get("rain",0.0))
        weather_desc=get_weather_description(int(current.get("weather_code",0)))


        # simulate delivery delay based on rain severity
        base_delay=random.uniform(4.0, 12.0)
        rain_penalty =rain_mm*random.uniform(2.5,4.0)
        avg_delay_minutes=round(base_delay + rain_penalty,2) 

        records.append({
            "city_name": city["city_name"],
            "latitude":city["latitude"],
            "longitude":city["longitude"],
            "full_date": today_str,
            "temperature_c": current.get("temperature_2m"),
            "humidity_pct":current.get("relative_humidity_2m"),
            "rain_mm": rain_mm,
            "weather_condition": weather_desc,
            "avg_delay_minutes": avg_delay_minutes,
        }) 
    df=pd.DataFrame(records)
    print(f"extracted {len(df)} city records successfully.")  
    return df
if  __name__=="__main__":
    df_raw=extract_weather_data()
    print(df_raw)







    
    