use weather_db_etl;

-- 1.average delivery  delay and rainfall by city
select
c.city_name,
count(f.record_id) as total_days_tracked,
round(avg(f.temperature_c), 2) as avg_temp_c,
round(avg(f.rain_mm), 2) as avg_rain_mm,
round(avg(f.avg_delay_minutes), 2) as avg _delay_mins
from fact_weather_delays f
join dim_cities c on f.city_id = c.city_id
group by c.city_name
order by avg_delay_mins desc;

-- impact of weather condition on delivery delays
select
weather_condition,
count(*) as observations,
round(avg(avg_delay_minutes), 2) as avg_delay_mins,
max(avg_delay_minutes) as max_delay_mins,
from fact_weather_delays f
group by weather_condition
order by avg_delay_mins desc;

-- weekday vs. weekend delay comparison
select
d.is_weekend,
d.day_of_week,
round(avg(f.avg_delay_minutes), 2) as avg_delay_mins,
from fact_weather_delays f
join dim_dates d on f.date_id = d.date_id
group by d.is_weekend, d.day_of_week
order by avg_delay_mins desc;
