"""Unit tests for the AQI health advisory service (T002)."""
import math
from datetime import datetime, timedelta, timezone

import pytest

from app.services.advisory_service import (
    advisory_for_aqi,
    freshness_fields,
    is_stale,
    parse_timestamp,
)


@pytest.mark.parametrize("aqi,band", [
    (0, "Good"), (50, "Good"),
    (51, "Satisfactory"), (100, "Satisfactory"),
    (101, "Moderately Polluted"), (200, "Moderately Polluted"),
    (201, "Poor"), (300, "Poor"),
    (301, "Very Poor"), (400, "Very Poor"),
    (401, "Severe"), (500, "Severe"), (750, "Severe"),
])
def test_band_boundaries(aqi, band):
    advisory = advisory_for_aqi(aqi)
    assert advisory is not None
    assert advisory.band == band
    assert advisory.headline
    assert advisory.guidance


@pytest.mark.parametrize("aqi", [None, -1, math.nan, math.inf, -math.inf, "bad", object()])
def test_missing_or_invalid_aqi_has_no_advisory(aqi):
    # FR-004: never invent an advisory without a reading.
    assert advisory_for_aqi(aqi) is None


def test_advisory_dict_shape():
    data = advisory_for_aqi(175).to_dict()
    assert data == {
        "band": "Moderately Polluted",
        "aqi_min": 101,
        "aqi_max": 200,
        "headline": "Air quality is moderately polluted",
        "guidance": data["guidance"],
    }
    assert "asthma" in data["guidance"]


NOW = datetime(2026, 12, 15, 12, 0, tzinfo=timezone.utc)


def test_fresh_reading_is_not_stale():
    measured = (NOW - timedelta(minutes=30)).isoformat()
    assert is_stale(measured, now=NOW) is False


def test_reading_older_than_one_hour_is_stale():
    measured = (NOW - timedelta(hours=1, seconds=1)).isoformat()
    assert is_stale(measured, now=NOW) is True


def test_unknown_time_freshness_is_none():
    assert is_stale(None, now=NOW) is None
    assert is_stale("not-a-time", now=NOW) is None
    assert parse_timestamp("") is None


def test_freshness_fields_normalise_to_utc():
    fields = freshness_fields("2026-12-15T17:00:00+05:30", source="station", now=NOW)
    assert fields["measured_at"] == "2026-12-15T11:30:00+00:00"
    assert fields["is_stale"] is False
    assert fields["source"] == "station"
