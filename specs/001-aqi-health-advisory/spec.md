# Feature Specification: AQI Health Advisory with Data Freshness

**Feature Branch**: `spec-kit-try`
**Created**: 2026-12-15
**Status**: Draft — for Takur's review, not yet approved for implementation

## User Scenarios & Testing

### User Story 1 - Know what today's AQI means for me (Priority: P1)

A user viewing the AQI dashboard sees a plain-language health advisory for the
current AQI band (e.g. who should limit outdoor exertion), instead of only a
number and pollutant values.

**Acceptance Scenarios**:

1. **Given** a current AQI reading, **When** the dashboard loads, **Then** the
   advisory for that AQI band is shown next to the reading.
2. **Given** no current reading, **When** the dashboard loads, **Then** no
   advisory is invented; a "data unavailable" state is shown.

### User Story 2 - Know how fresh the data is (Priority: P2)

A user can see when the displayed reading was measured and whether a forecast
value is modelled rather than measured.

**Acceptance Scenarios**:

1. **Given** a reading older than one hour, **When** it is displayed, **Then**
   it is labelled stale with its measurement time.
2. **Given** an LSTM forecast value, **When** it is displayed, **Then** it is
   labelled as a forecast, not a measurement.

## Requirements

- **FR-001**: System MUST map each AQI band to a fixed, reviewed advisory text.
- **FR-002**: System MUST display measurement time and source for readings.
- **FR-003**: System MUST label forecast values as modelled.
- **FR-004**: System MUST NOT show an advisory when no reading exists.

## Open Questions

- Advisory wording source: CPCB bands or a custom table?
- Stale threshold: 1 hour, or per data provider?
