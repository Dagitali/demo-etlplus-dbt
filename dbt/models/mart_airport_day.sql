select station, observation_date, source_mode,
       count(*) as observations,
       count(*) filter (where weather_risk = 'elevated') as elevated_observations,
       count(*) filter (where weather_risk = 'unknown') as unknown_observations,
       count(*) filter (where incomplete_measurements) as incomplete_observations,
       round(100.0 * count(*) filter (where weather_risk = 'elevated') / count(*), 2)
           as elevated_observation_pct,
       max(wind_kmh) as max_wind_kmh, min(visibility_m) as min_visibility_m
from {{ ref('fct_weather_risk') }}
group by station, observation_date, source_mode
