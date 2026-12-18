# Pantry Stock & Alert Board

A lightweight inventory and expiration tracker built for community food pantries, mosques, and mutual-aid groups. Runs on SQLite, Python, and a single HTML dashboard—no cloud database or paid hosting required.

## Tech Stack
- **SQL (SQLite):** Stores item names, categories, quantities, minimums, and expiration dates (`schema.sql`).
- **Python:** Audits the database, flags low-stock or expiring-soon items, and outputs `status.json` (`audit.py`).
- **HTML / CSS / JavaScript:** Displays the stock board on any phone or computer and builds a ready-to-paste Claude prompt (`index.html`).
- **Google Apps Script (Optional):** Watches a Google Form donation log and emails the coordinator automatically (`apps-script.gs`).

## How to Run Locally
1. **Run the audit script:**
   ```bash
   python audit.py
