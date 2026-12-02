select station, observation_date, count(*) from {{ ref('mart_airport_day') }}
group by 1, 2 having count(*) != 1
