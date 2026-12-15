"""AQI health advisory and data-freshness helpers.

Advisory bands follow India's CPCB National AQI categories
(Good / Satisfactory / Moderately Polluted / Poor / Very Poor / Severe)
with plain-language health guidance paraphrased from CPCB's published
health-impact descriptions for each band. The text is fixed and reviewed
here so every client shows the same wording (FR-001).

No advisory is produced for a missing or invalid AQI value (FR-004):
callers must show a "data unavailable" state instead of inventing one.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

# A reading older than this is labelled stale (spec User Story 2).
DEFAULT_STALE_AFTER = timedelta(hours=1)


@dataclass(frozen=True)
class Advisory:
    band: str
    aqi_min: int
    aqi_max: int | None  # None = open-ended (Severe)
    headline: str
    guidance: str

    def to_dict(self) -> dict:
        return {
            "band": self.band,
            "aqi_min": self.aqi_min,
            "aqi_max": self.aqi_max,
            "headline": self.headline,
            "guidance": self.guidance,
        }


# CPCB National AQI bands with paraphrased health guidance.
_ADVISORY_BANDS: tuple[Advisory, ...] = (
    Advisory(
        band="Good", aqi_min=0, aqi_max=50,
        headline="Air quality is good",
        guidance="Minimal health impact. Enjoy outdoor activities as normal.",
    ),
    Advisory(
        band="Satisfactory", aqi_min=51, aqi_max=100,
        headline="Air quality is satisfactory",
        guidance=(
            "Minor breathing discomfort is possible for sensitive people. "
            "Most people can continue outdoor activities."
        ),
    ),
    Advisory(
        band="Moderately Polluted", aqi_min=101, aqi_max=200,
        headline="Air quality is moderately polluted",
        guidance=(
            "People with lung or heart conditions, asthma, children and "
            "older adults may feel breathing discomfort. Consider reducing "
            "prolonged or heavy outdoor exertion."
        ),
    ),
    Advisory(
        band="Poor", aqi_min=201, aqi_max=300,
        headline="Air quality is poor",
        guidance=(
            "Most people may feel breathing discomfort on prolonged outdoor "
            "exertion. Reduce heavy outdoor activity and consider a mask "
            "outdoors."
        ),
    ),
    Advisory(
        band="Very Poor", aqi_min=301, aqi_max=400,
        headline="Air quality is very poor",
        guidance=(
            "Prolonged exposure can cause respiratory illness. Avoid heavy "
            "outdoor exertion, keep windows closed where possible, and wear "
            "a well-fitting mask outdoors."
        ),
    ),
    Advisory(
        band="Severe", aqi_min=401, aqi_max=None,
        headline="Air quality is severe",
        guidance=(
            "Air pollution can affect healthy people and seriously impact "
            "those with existing conditions. Stay indoors as much as "
            "possible and avoid outdoor exertion."
        ),
    ),
)


def advisory_for_aqi(aqi: float | None) -> Advisory | None:
    """Return the CPCB-band advisory for ``aqi``, or None if unavailable.

    None is returned for missing, non-numeric, NaN/infinite or negative
    values so callers never invent an advisory (FR-004).
    """
    if aqi is None:
        return None
    try:
        value = float(aqi)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(value) or value < 0:
        return None
    for advisory in _ADVISORY_BANDS:
        if advisory.aqi_max is None or value <= advisory.aqi_max:
            return advisory
    return _ADVISORY_BANDS[-1]  # pragma: no cover - open-ended last band


def parse_timestamp(value: str | datetime | None) -> datetime | None:
    """Parse an ISO-8601 timestamp into an aware UTC datetime, or None."""
    if value is None:
        return None
    if isinstance(value, datetime):
        parsed = value
    else:
        text = str(value).strip()
        if not text:
            return None
        try:
            parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def is_stale(
    measured_at: str | datetime | None,
    *,
    now: datetime | None = None,
    stale_after: timedelta = DEFAULT_STALE_AFTER,
) -> bool | None:
    """True if the reading is older than ``stale_after``.

    Returns None when the measurement time is unknown/unparseable, so the
    client can avoid claiming freshness it cannot verify.
    """
    measured = parse_timestamp(measured_at)
    if measured is None:
        return None
    reference = now or datetime.now(timezone.utc)
    if reference.tzinfo is None:
        reference = reference.replace(tzinfo=timezone.utc)
    return (reference.astimezone(timezone.utc) - measured) > stale_after


def freshness_fields(
    measured_at: str | datetime | None,
    *,
    source: str | None = None,
    now: datetime | None = None,
    stale_after: timedelta = DEFAULT_STALE_AFTER,
) -> dict:
    """Build the measured_at / is_stale / source response fields (FR-002)."""
    measured = parse_timestamp(measured_at)
    return {
        "measured_at": measured.isoformat() if measured else None,
        "is_stale": is_stale(measured, now=now, stale_after=stale_after),
        "source": source,
    }
