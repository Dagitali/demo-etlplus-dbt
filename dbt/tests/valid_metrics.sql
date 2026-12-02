select * from {{ ref('mart_airport_day') }}
where elevated_observation_pct not between 0 and 100
   or elevated_observations + unknown_observations > observations
   or incomplete_observations > observations
