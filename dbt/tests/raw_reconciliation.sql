select coalesce(r.observation_id, f.observation_id) as observation_id
from {{ source('raw', 'weather') }} r
full outer join {{ ref('fct_weather_risk') }} f using (observation_id)
where r.observation_id is null or f.observation_id is null
   or r.wind_kmh is distinct from f.wind_kmh
   or r.visibility_m is distinct from f.visibility_m
