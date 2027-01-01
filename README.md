# Bharat Atlas — V6 foundation

An independent, installable educational atlas with six workspaces. This is a **functional foundation covering the V2–V6 architecture**, not an exhaustive national GIS or a fully verified publication. No ChatGPT service is required.

## Run locally

Extract the ZIP, then from its root run `python3 -m http.server 8080` and open `http://localhost:8080`. Do not double-click index.html: fetch and service workers require a web origin. Use HTTPS in production. Install from the browser menu; after the service worker has installed, the core application and 293 learning records work offline. Online map providers and configured server services need connectivity. The application works without MapLibre by using the bundled SVG physical map.

## Static deployment

Upload all files (including api/v1 and icons) to GitHub Pages, Codeberg Pages, or a static web server. For GitHub Pages use a public repository, Settings > Pages > Deploy from branch > main / root. Do not upload private credentials. The included `Caddyfile` and `compose.yaml` provide independent HTTPS deployment once a domain points to the host (`ATLAS_DOMAIN=your.domain docker compose up -d`). The static server has no shared editorial accounts or backend. Local submissions and saved records remain on the user's browser. Export proposal JSON and review it in a repository before publishing.

## Data and online map configuration

`config.js` has optional MapLibre bundle URLs (pinned CDN defaults; replace with locally hosted MapLibre JS/CSS for complete independence), street/satellite XYZ tile URLs, attribution, DEM TileJSON and encoding. The default map does not use external tiles, and 3D/satellite buttons show a configuration message until providers are configured. Configure only licensed sources with CORS and appropriate redistribution rights. The bundled offline land is Natural Earth, **not official Indian political boundaries**. No inferred official boundaries, river paths, forest polygons or scientific values are fabricated. Download/obtain approved official datasets, confirm rights, transform to EPSG:4326 and simplify in QGIS/GDAL before importing. GeoJSON upload checks structure, coordinate ranges, geometry types, closed rings, duplicate IDs and size, not topology or authenticity. For large layers, use a proper vector-tile service rather than browser storage.

Example configured layer (replace all placeholders with actual licensed data):
```js
layers: [{id:'districts',name:'District boundaries',kind:'District boundary',url:'data/districts.geojson',source:'Publisher and dataset ID',license:'Applicable licence',date:'Dataset release date',color:'#537b96',enabled:true}]
```

Official sources are listed in Administration. Survey of India: https://surveyofindia.gov.in/pages/outline-maps-of-india. For protected species, omit sensitive precise coordinates. Offline downloads of public OSM tiles are not supported; see https://operations.osmfoundation.org/policies/tiles/.

## Public data API

Static, read-only endpoints `api/v1/catalog.json`, `api/v1/places.json`, `api/v1/places.geojson`. All contain the original starter release; local edits are not included automatically. Use `python3 validate.py` before deployment. CSV and GeoJSON exports are available in GIS Studio. No server-side query API or write API is included.

## Optional AI

The local assistant performs keyword retrieval, not generative AI. Configure `aiEndpoint` to a same-origin POST endpoint accepting `{question: string}` and returning `{answer: string}`. An optional Python server (`server.py`) provides retrieval-augmented answers through a locally running Ollama instance, plus static hosting, with no hosted API keys. It is a local development server only; do not expose it publicly without authentication, request limiting, TLS and monitoring. `OLLAMA_MODEL` defaults to `llama3.2`; install/pull the model separately. Start `python3 server.py`, set `aiEndpoint:'/api/live/ask'` in config.js. AI responses can be inaccurate and must be verified.

## Scope and limitations

- Implemented: six workspaces, existing 293 entries, state/category/text filters, pan/zoom, place details, saved places, selectable custom GeoJSON layers, structural validator, timeline/site associations, two schematic learning routes, guided map tours, sample regional language associations, original curriculum-aligned lessons, state quiz and blank map exam, flashcard local review, teacher worksheet, partial Hindi/Kannada learning controls, speech synthesis, measurement, radius search, count charts, imported-attribute choropleth, administrative feature search, CSV/GeoJSON export, local editorial submissions and approval, related-place graph, keyword assistant, optional AI adapter, PWA shell and offline starter data.
- Requires data: authoritative boundaries, district/village coverage, complete rivers/forests/wetlands/dams, geology, agriculture/soil, historical kingdom polygons, actual language distributions, official statistical maps. Layer slots and imports are implemented, no nationwide datasets supplied.
- Requires online configuration: MapLibre dependency, terrain DEM, satellite imagery, optional street map, AI model. No 360-degree photographs, authoritative historical route reconstructions, full translations or full NCERT/UPSC/SSC syllabus. Tours are map-based. Local editorial workflow is not a secure shared admin portal. Statistical charts report atlas entries, not population. Professional analysis is approximate, not survey-grade.
- Production gaps: shared authentication, PostGIS/vector tile processing, large-scale data ingestion, security audit, accessibility audit, topology validation, load tests and actual public deployment. No claim of exhaustive coverage.

## Security

Untrusted text is escaped, imported GeoJSON size and structure are bounded, AI requests must be same-origin, and CSV formula-leading cells are neutralized. No credentials in the client. Review supplied Caddy headers and run tests before deployment. Third-party dependencies and tile providers need separate review. Code MIT; starter notes CC BY 4.0; see DATA-LICENSE.md. See FEATURE-MATRIX.md for per-feature status and TEST-REPORT.md for observed tests.
