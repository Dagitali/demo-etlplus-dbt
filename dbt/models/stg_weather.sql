select observation_id, station, observed_at, observation_date,
       wind_kmh, visibility_m, source_mode, loaded_at
from {{ source('raw', 'weather') }}
