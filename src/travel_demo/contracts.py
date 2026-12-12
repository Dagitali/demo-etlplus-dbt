"""
Validate untrusted weather records at the JSON boundary.
"""

from __future__ import annotations

import math
from typing import NotRequired, TypedDict, cast


class Measurement(TypedDict):
    """
    Represent a nullable physical value and optional WMO unit code.
    """

    value: float | None
    unitCode: NotRequired[str]


class Properties(TypedDict):
    """
    Describe the station, timestamp and optional weather measurements.
    """

    timestamp: str
    station: str
    windSpeed: NotRequired[Measurement]
    visibility: NotRequired[Measurement]


class Feature(TypedDict):
    """
    Describe validated NWS properties while retaining original JSON extras.
    """

    properties: Properties


class LoadResult(TypedDict):
    """
    Describe a successful partition load and its provenance.
    """

    day: str
    rows: int
    source_mode: str
    manifest: NotRequired[str]
    replayed: NotRequired[bool]


def parse_features(value: object) -> list[Feature]:
    """
    Validate feature shapes before exposing typed records to ingestion.

    Parameters
    ----------
    value : object
        Untrusted JSON feature array, with optional additional source fields.

    Returns
    -------
    list[Feature]
        Validated original features; nulls and extra source fields are
        retained.

    Raises
    ------
    ValueError
        If required shapes, strings, units or finite numeric values are
        invalid.
    """
    if not isinstance(value, list):
        raise ValueError('NWS features must be an array')
    for item in value:
        if not isinstance(item, dict) or not isinstance(item.get('properties'), dict):
            raise ValueError('Feature properties must be an object')
        properties = item['properties']
        if any(
            not isinstance(properties.get(key), str) for key in ('station', 'timestamp')
        ):
            raise ValueError('Station and timestamp must be strings')
        for key in ('windSpeed', 'visibility'):
            if key not in properties:
                continue
            measure = properties[key]
            if not isinstance(measure, dict) or 'value' not in measure:
                raise ValueError('Measurement must contain a nullable value')
            number = measure['value']
            if number is not None and (
                isinstance(number, bool)
                or not isinstance(number, (int, float))
                or not math.isfinite(number)
            ):
                raise ValueError('Measurement must be finite numeric data or null')
            if 'unitCode' in measure and not isinstance(measure['unitCode'], str):
                raise ValueError('Measurement unit must be a string')
    return cast(list[Feature], value)


def next_page(payload: object) -> str | None:
    """
    Validate the optional pagination link without following it.

    Parameters
    ----------
    payload : object
        Decoded NWS collection.

    Returns
    -------
    str or None
        Absolute next-page link, or None when pagination ends.

    Raises
    ------
    ValueError
        If pagination metadata is malformed.
    """
    if not isinstance(payload, dict):
        raise ValueError('Collection must be an object')
    pagination = payload.get('pagination', {})
    if not isinstance(pagination, dict):
        raise ValueError('Pagination must be an object')
    link = pagination.get('next')
    if link is not None and not isinstance(link, str):
        raise ValueError('Next-page link must be a string')
    return link or None
