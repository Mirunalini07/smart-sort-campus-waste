# Technical Design - Smart Sort

## Goal
Make waste sorting easy at the point of disposal (QR guide in Tamil/English) and give housekeeping staff simple data (overflow reports, weights by category).

## Architecture
```mermaid
flowchart LR
  U[Student / staff phone] -- scans QR --> W[Flask web app]
  P[Printed QR on bin] -. encodes BASE_URL/bin/CODE .-> U
  W --> G[Guide page EN/TA]
  W --> R[POST /report]
  S[Housekeeping / coordinator] -- login --> D[Dashboard]
  R --> DB[(SQLite)]
  D --> DB
  S -- log weight / resolve --> D
```

## Components
| Component | File | Role |
|---|---|---|
| Web app | `app.py` | Routes, auth, validation |
| Data layer | `db.py`, `data/sample_data.sql` | Schema, connection, sample data |
| Guide content | `content.py` | Bilingual sorting lists and UI strings |
| QR tool | `scripts/generate_qr.py` | One PNG per bin |
| UI | `templates/`, `static/style.css` | Mobile-first pages, no external CDN |

## Data model
- `bins(code PK, location, category)` - category: wet, dry, recyclable, ewaste
- `reports(id, bin_code FK, status, note, resolved, created_at)`
- `waste_logs(id, bin_code FK, weight_kg, created_at)`

## User flows
1. **Sort:** scan QR -> `/bin/<code>` -> see what goes in / stays out (switch EN/TA).
2. **Report:** same page -> choose issue -> `POST /report` -> thank-you message.
3. **Manage:** staff sign in -> `/dashboard` -> review open reports, mark resolved, log weights.

## Security and privacy
- Public pages collect no personal data (no names, accounts or IPs stored).
- Dashboard actions need the admin password (`ADMIN_PASSWORD`) and a signed session cookie.
- All SQL uses parameter binding; Jinja autoescapes output; inputs are validated (status whitelist, bin existence, non-negative weight, note length).

## Limitations and next steps
- Single shared admin password: move to per-user accounts for production.
- Report spam: add rate limiting or a campus-network restriction.
- Offline: printed guidance stays on bins; consider a PWA cache later.
- Scale: swap SQLite for PostgreSQL if many campuses share one server.

## KPIs
Segregation accuracy (weekly audit), QR scans, overflow reports per bin, time to resolve.
