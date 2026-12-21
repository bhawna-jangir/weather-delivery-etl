# creating database

create database if not exists weather_db_etl;
use weather_db_etl;

# creating 1st dimension  table

create table if not exists dim_city(
    city_id int auto_increment primary key,
    city_name varchar(30) not  null unique,
    latitude decimal(8, 4) not null ,
    longitude decimal(8, 4) not null 
);

# creating 2nd dimension table

create table if not exists dim_date(
    date_id int auto_increment primary key,
    full_date date not null unique,
    day_of_week varchar(15) not null,
    is_weekend boolean not null,
    year_num int not null
    );


# creating fact table 
create table if not exists fact_weather_delays(
    record_id int auto_increment primary key,
    city_id int not null,
    date_id int not null,
    temperature_c decimal(5, 2),
    humidity_pct int,
    rain_mm decimal(6, 2) default 0.00,
    weather_condition varchar(50),
    avg_delay_minutes decimal(6, 2),
    recorded_at timestamp default current_timestamp,
    foreign key (city_id) references dim_city(city_id),
    foreign key (date_id) references dim_date(date_id),
    unique key unique_city_date (city_id,date_id)
)  ;  
