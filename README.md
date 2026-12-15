# PLASS Riemann

Static progressive web app, with no runtime dependencies, API keys, or Google requests on mathematical pages. The app shell launches at Welcome; the left menu opens seven section tables of contents. A worker computes requested plots in the background, and the eight most recent calculations are cached in memory. The service worker caches the app for offline use after initial installation.

## Deploy

Copy the files in this repository into a public GitHub Pages repository named `plass-riemann`. Enable GitHub Pages on the root of `main`. The app QR code is generated for `https://mabaya8825.github.io/plass-riemann/`. If a different public URL is used, regenerate the QR code and update the relevant conditional check in app.js. All application paths are relative.

## Data maintenance

The source is the native [PLASS Riemann Database](https://docs.google.com/spreadsheets/d/1oXXnLXgjzg9gPIycWXnFATFMcc0b_C89qC947AZor_I/edit). Edit and verify data there, then export to XLSX and run `python sync_catalog.py exported_database.xlsx catalog.json`. Commit the new catalog and increment the cache version in `sw.js`. This deliberately avoids a network dependency on Google Sheets for each visitor. The current snapshot contains 50 zeros, 20 visualization settings, five prime-count examples, and five lessons. The zero coordinates were computed with mpmath at 35 decimal digits and checked with residual less than 1e-25. These checks do not constitute a proof of the Riemann hypothesis.

The live Euler-transformed eta series is approximate and limited to 0.05–0.95 real coordinate, 0–100 imaginary coordinate. The surface view clips heights at magnitude 6. The dedicated message board is intentionally disabled until a separate board backend is provisioned. Browser-level tests remain necessary on the deployed site; numerical worker tests and JavaScript syntax checks were completed. The native sheet is the editorial source; automatic scheduled refresh is not configured.
