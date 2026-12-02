{{ config(materialized='incremental', unique_key='observation_id',
          incremental_strategy='delete+insert',
          pre_hook="{% if is_incremental() %}delete from {{ this }} where observation_date = cast('{{ var('partition_date') }}' as date){% endif %}") }}

-- Descriptive screening proxy, not an aviation operating minimum or delay prediction.
select *,
    case when wind_kmh >= 40 or visibility_m < 1600 then 'elevated'
         when wind_kmh is null or visibility_m is null then 'unknown'
         else 'normal' end as weather_risk,
    wind_kmh is null or visibility_m is null as incomplete_measurements
from {{ ref('stg_weather') }}
{% if is_incremental() %}
where observation_date = cast('{{ var("partition_date") }}' as date)
{% endif %}
