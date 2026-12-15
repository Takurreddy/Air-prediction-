"""Contract tests for advisory/freshness/forecast fields (T005).

These exercise the response schemas exactly as the routers populate them,
without needing live InfluxDB/Postgres services.
"""
from datetime import datetime, timedelta, timezone

from app.schemas.prediction import PredictionOut
from app.schemas.reading import AirQualityOut
from app.services.advisory_service import advisory_for_aqi, freshness_fields

NOW = datetime(2026, 12, 15, 12, 0, tzinfo=timezone.utc)
SOURCE = "station reading (InfluxDB air_quality)"


def _reading(aqi, measured_at):
    """Mirror app.routers.readings.get_air_quality response assembly."""
    advisory = advisory_for_aqi(aqi)
    return AirQualityOut(
        station_id="station-1", city="Delhi", latitude=28.6, longitude=77.2,
        timestamp=measured_at, aqi=aqi,
        advisory=advisory.to_dict() if advisory else None,
        **freshness_fields(measured_at, source=SOURCE, now=NOW),
    )


def test_fresh_reading_contract():
    data = _reading(85, (NOW - timedelta(minutes=10)).isoformat()).model_dump()
    assert data["advisory"]["band"] == "Satisfactory"
    assert data["advisory"]["guidance"]
    assert data["is_stale"] is False
    assert data["measured_at"] is not None
    assert data["source"] == SOURCE


def test_stale_reading_contract():
    data = _reading(260, (NOW - timedelta(hours=3)).isoformat()).model_dump()
    assert data["advisory"]["band"] == "Poor"
    assert data["is_stale"] is True
    assert data["measured_at"] == (NOW - timedelta(hours=3)).isoformat()


def test_missing_reading_has_no_advisory():
    data = _reading(None, NOW.isoformat()).model_dump()
    assert data["aqi"] is None
    assert data["advisory"] is None  # FR-004


def test_forecast_labelling_contract():
    data = PredictionOut(
        station_id="station-1", predicted_for=NOW.isoformat(),
        pm25=40.0, pm10=70.0, no2=20.0, so2=5.0,
        predicted_aqi=120.0, category="Unhealthy for Sensitive Groups",
        model_version="v1", is_forecast=True, model="LSTM (v1)",
    ).model_dump()
    assert data["is_forecast"] is True  # FR-003
    assert data["model"] == "LSTM (v1)"
