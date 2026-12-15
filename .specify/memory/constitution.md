# AirAware India Constitution

## Core Principles

### I. Data honesty first
AQI readings, forecasts and route exposure estimates must show their source and
freshness. Stale, missing or modelled data must never be presented as a live
measurement.

### II. Existing stack is the default
React frontend in `AQI-Project/`, FastAPI backend in
`route-air-quality-backend/`, LSTM forecasting, Leaflet/OSRM routing. New
features extend these; replacing a layer needs a written reason in the plan.

### III. Secrets stay out of git
Credentials for Supabase, Twilio, data providers and databases live only in
local `.env` files. `.env.example` documents names, never values.

### IV. Test the backend contract
API changes ship with tests under `route-air-quality-backend/tests/` covering
the success path and the missing/stale-data path.

### V. Small, reviewable changes
One feature per branch and pull request. Spec, plan and tasks are written
before implementation code.

## Development Workflow

Spec-driven development with Spec Kit: `/speckit-constitution`,
`/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-tasks`,
`/speckit-implement`. No implementation starts before the spec is reviewed.

## Governance

This constitution supersedes ad-hoc practices. Amendments are documented in
the pull request that changes it.

**Version**: 1.0.0 | **Ratified**: 2026-12-15 | **Last Amended**: 2026-12-15
