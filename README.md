# Mink by Encom

A locally hosted CRM and company operations dashboard designed for Encom Digital's sales, marketing, catalogue and after-sales workflows.

## Run locally

From this folder, run:

```powershell
python -m http.server 8000
```

Then open `http://localhost:8000` in your browser.

## Included workflows

- Customer, CRM, campaign, task and service-request forms with local browser storage
- A clean, empty operational workspace: no fictional customers, sales, support or campaign data
- Searchable Encom product catalogue populated from the supplied 2026 inventory workbooks
- 1,061 products across accessories, laptops, mobile phones, audio, power, desktops, AIOs, tablets and servers
- Downloadable JSON exports for local backup

## Refreshing the catalogue

When an Encom inventory workbook changes, run:

```powershell
python tools\extract_catalogue.py
```

This rebuilds `products.json`, which the browser app reads directly.

Google Drive backup requires a production OAuth connection using Encom's approved Google account and credentials.
