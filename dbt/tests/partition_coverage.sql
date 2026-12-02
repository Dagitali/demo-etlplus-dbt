-- Every selected day must contain all three airports, even if measures are null.
select station from (values ('KBOS'), ('KJFK'), ('KEWR')) as expected(station)
where station not in (
    select station from {{ ref('mart_airport_day') }}
    where observation_date = cast('{{ var("partition_date") }}' as date)
)
