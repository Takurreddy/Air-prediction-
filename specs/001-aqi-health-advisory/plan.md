# Implementation Plan: AQI Health Advisory with Data Freshness

**Branch**: `spec-kit-try` | **Date**: 2026-12-15 | **Spec**: [spec.md](./spec.md)

## Summary

Add a plain-language health advisory and data-freshness labelling to the AQI
dashboard. Advisory mapping lives in the backend so every client shows the
same reviewed text; the frontend only renders what the API returns.

## Technical Context

- **Frontend**: React in `AQI-Project/frontend/` (`src/App.js` and components)
- **Backend**: FastAPI in `route-air-quality-backend/app/`
  - Readings: `app/routers/readings.py`, `app/schemas/reading.py`
  - Predictions: `app/routers/predictions.py`, `app/services/ml_interface.py`
  - Tests: `route-air-quality-backend/tests/`
- **Storage**: No schema change. Advisory is derived from the AQI value at
  response time; freshness is derived from the reading timestamp.
- **Constraints**: Constitution I (data honesty) and IV (backend contract
  tests). No new external services, no secrets.

## Design

1. **Advisory table** (`app/services/advisory_service.py`, new): pure function
   `advisory_for_aqi(aqi) -> Advisory | None` mapping CPCB-style bands
   (0–50, 51–100, 101–200, 201–300, 301–400, 401+) to fixed reviewed text.
   Returns `None` for missing/invalid AQI (FR-004).
2. **Reading response** (`app/schemas/reading.py`): add optional fields
   `advisory`, `measured_at`, `is_stale` (older than 1 hour, configurable),
   `source`. Backward compatible: existing clients ignore new fields.
3. **Prediction response** (`app/schemas/prediction.py`): add
   `is_forecast: true` and `model` label so modelled values are never shown
   as measurements (FR-003).
4. **Frontend**: dashboard component renders advisory text beside the AQI
   value, a stale badge with measurement time when `is_stale`, and a
   "Forecast" label on predicted values. No advisory UI when API sends none.

## Risks

- Advisory wording must be reviewed before release (health claims).
- Timestamp timezone handling: store/return UTC, render in local time.

## Constitution Check

- I. Data honesty: freshness + forecast labelling are the feature. Pass.
- II. Existing stack: extends FastAPI + React only. Pass.
- III. Secrets: none added. Pass.
- IV. Tests: contract tests planned in tasks.md. Pass.
- V. Small change: one branch, spec → plan → tasks before code. Pass.
