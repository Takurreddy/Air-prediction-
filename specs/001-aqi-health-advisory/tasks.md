# Tasks: AQI Health Advisory with Data Freshness

**Input**: [spec.md](./spec.md), [plan.md](./plan.md)

## Phase 1: Backend advisory service

- [x] T001 Create `route-air-quality-backend/app/services/advisory_service.py`
      with the AQI band table and `advisory_for_aqi()` (FR-001, FR-004)
- [x] T002 Unit tests for every band boundary and missing/invalid AQI in
      `route-air-quality-backend/tests/test_advisory_service.py`

## Phase 2: API contract

- [x] T003 Add `advisory`, `measured_at`, `is_stale`, `source` to
      `app/schemas/reading.py` and populate them in `app/routers/readings.py`
      (FR-002)
- [x] T004 Add `is_forecast` and `model` to `app/schemas/prediction.py` and
      populate them in `app/routers/predictions.py` (FR-003)
- [x] T005 Contract tests: fresh reading, stale reading, missing reading,
      forecast labelling

## Phase 3: Frontend

- [x] T006 Render advisory beside the AQI value on the dashboard; hide the
      advisory block when the API returns none
- [x] T007 Stale badge with measurement time; "Forecast" label on predicted
      values

## Phase 4: Review

- [x] T008 Review advisory wording against CPCB band guidance before merge
- [x] T009 Update README feature list with health advisory + freshness

## Implementation notes (2026-12-15)

- T008: Advisory bands/wording reviewed against CPCB National AQI categories
  (Good, Satisfactory, Moderately Polluted, Poor, Very Poor, Severe) and
  paraphrased from CPCB health-impact guidance; see
  `app/services/advisory_service.py`. Final wording should still get a human
  review before release, per plan risks.
- Backend tests: `python -m pytest --noconftest -q
  tests/test_advisory_service.py tests/contract/test_advisory_contract.py`
  (29 passed). `--noconftest` avoids the full app/DB fixtures in
  `tests/conftest.py`, which need the complete backend dependency set.
