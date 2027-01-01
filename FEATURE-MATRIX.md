# V2–V6 feature matrix

**Available** = implementation included, not a guarantee of browser verification. **Data required** = selectable layer/import functionality provided, national dataset not included. **Partial** = narrower implementation than full roadmap. **Configuration required** = external component or deployment required.

| Area | Requested capability | Delivery status |
|---|---|---|
| Geography | Official state and national boundaries | Data required: official GeoJSON import; Natural Earth physical context only |
| Geography | District and village navigation | Data required: search and focus imported feature attributes, no complete hierarchy |
| Geography | River network geometries | Data required: line rendering, 26 existing river point entries |
| Geography | Forest and protected area boundaries | Data required: polygon rendering, existing forest points |
| Geography | Mountain and terrain layers | Partial: mountain points, imported layers; DEM configuration required |
| Geography | Lakes, wetlands and dams | Partial: existing water points and layer slots, no comprehensive geometries |
| Geography | Agriculture and soil maps | Data required |
| Geography | Mineral and geological maps | Data required |
| History | Historical timeline | Available: nine illustrative periods with associated-site filtering |
| History | Ancient kingdoms | Partial: era notes; historic boundary polygons require data |
| History | Historical trade routes | Partial: two explicitly schematic learning routes; not reconstructed routes |
| History | Archaeological catalogue | Partial: curated starter heritage entries |
| History | Heritage monuments | Partial: existing 88 heritage entries |
| History | Cultural and linguistic atlas | Partial: eight illustrative regional language associations; no distribution geometry |
| History | Virtual heritage tours | Partial: four guided map journeys; no 360-degree media |
| Education | NCERT learning mode | Partial: independent curriculum-aligned sample lessons, not full syllabus |
| Education | UPSC and SSC preparation | Partial: independent topic lessons and place-based quizzes, not full courses |
| Education | Blank-map examinations | Available: four candidate points and feedback |
| Education | Flashcards and revision | Available: local review scheduling and bookmarks |
| Education | Multilingual learning | Partial: English notes, selected Hindi/Kannada control translations |
| Education | Teacher resources | Available: text worksheet and answer key |
| Education | Offline learning | Implemented: service worker caches bundled data and shell; browser verification blocked |
| GIS | 3D terrain | Configuration required: MapLibre and licensed DEM TileJSON |
| GIS | Satellite imagery | Configuration required: licensed XYZ source |
| GIS | Spatial analysis | Available: approximate distance, area, radius search |
| GIS | Statistical maps | Available: numeric imported attribute colour scale; official statistics require data |
| GIS | Custom GIS uploads | Available: bounded WGS84 GeoJSON validation and rendering |
| GIS | GIS data exports | Available: CSV and GeoJSON, not KML/GeoPackage |
| GIS | Public API | Partial: static read-only JSON/GeoJSON endpoints |
| Platform | MapLibre migration | Partial: optional MapLibre engine integration; external library not bundled or live-tested |
| Platform | Dataset validation pipeline | Available: Python starter check and JS geometry validator; no authoritative source reconciliation |
| Platform | Source and licence management | Available: layer metadata and publisher catalogue |
| Platform | Progressive Web App | Implemented manifest, icons and service worker; installation unverified |
| Platform | Community contributions | Partial: local proposal creation/export; no shared service |
| Platform | Editorial administration | Partial: local approval/rejection; no authentication or server database |
| Platform | Knowledge graph | Partial: computed related-place suggestions; no curated semantic graph database |
| Platform | Optional AI assistant | Local retrieval available; optional Ollama development adapter untested |
| Platform | Independent production hosting | Static deployment instructions and Caddy/Docker template; not deployed |
| Platform | Security and automated testing | Partial: basic safeguards, passing unit tests, included smoke test; no security audit |
