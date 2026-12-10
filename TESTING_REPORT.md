# Testing report

## Automated checks

Backend tests are provided in `backend/tests/test_analysis.py`: health response, short-input rejection, exact quote evidence in fallback, missing budget detection, removal of fabricated evidence, explicit details, and brief/question generation.

Run with `pytest backend/tests -q`. The frontend production build can be checked with `cd frontend; npm install; npm run build`.

## Results

`py -m pytest -q`: **6 passed**. The run emitted one Starlette deprecation warning about its current `httpx` test-client integration; this did not affect the results.

`npm run build` in `frontend`: **passed**. TypeScript project checking completed and Vite generated the production bundle. No deployed service or browser/device automation was run.

## Coverage gaps

The test suite does not yet exercise the external LLM, real clipboard permissions, print dialog/PDF contents, all local edits, browser history limits, or viewport screenshots. Manual verification is required for mobile/tablet layouts and accessibility with keyboard/screen reader.
