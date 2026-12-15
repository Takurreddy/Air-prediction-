# Tasks: AQI Health Advisory with Data Freshness

**Input**: [spec.md](./spec.md), [plan.md](./plan.md)

## Phase 1: Backend advisory service

- [ ] T001 Create `route-air-quality-backend/app/services/advisory_service.py`
      with the AQI band table and `advisory_for_aqi()` (FR-001, FR-004)
- [ ] T002 Unit tests for every band boundary and missing/invalid AQI in
      `route-air-quality-backend/tests/test_advisory_service.py`

## Phase 2: API contract

- [ ] T003 Add `advisory`, `measured_at`, `is_stale`, `source` to
      `app/schemas/reading.py` and populate them in `app/routers/readings.py`
      (FR-002)
- [ ] T004 Add `is_forecast` and `model` to `app/schemas/prediction.py` and
      populate them in `app/routers/predictions.py` (FR-003)
- [ ] T005 Contract tests: fresh reading, stale reading, missing reading,
      forecast labelling

## Phase 3: Frontend

- [ ] T006 Render advisory beside the AQI value on the dashboard; hide the
      advisory block when the API returns none
- [ ] T007 Stale badge with measurement time; "Forecast" label on predicted
      values

## Phase 4: Review

- [ ] T008 Review advisory wording against CPCB band guidance before merge
- [ ] T009 Update README feature list with health advisory + freshness
