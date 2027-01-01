# Test report

Executed in the creation environment:
- `node --check app.js`: PASS.
- `node --check sw.js`: PASS.
- `python validate.py`: PASS, 293 unique starter entries, 36 state/UT labels and coordinate range checks.
- `node tests/unit.cjs`: PASS, spherical distance, approximate area, accepted polygon, rejected invalid coordinate and unclosed ring, 293 bundled geometries.
- `python tests/smoke.py`: BLOCKED before navigation by managed Chromium policy (`net::ERR_BLOCKED_BY_ADMINISTRATOR`), both localhost and loopback. No UI, service worker, browser install, offline reload, or end-to-end feature result is claimed.
- MapLibre library download unavailable in this environment. External maps, DEM, satellite and Ollama were not exercised. Caddy/Docker production deployment was not exercised.

To reproduce browser tests on a normal development machine: install Python Playwright, have Chromium installed (adjust executable path if necessary), serve the root on port 8765, run `python tests/smoke.py http://localhost:8765/`. The script expects the unmodified starter release and uses a fresh browser context. Test fixture proposals and geometries remain in that temporary context, not the distributed data.
