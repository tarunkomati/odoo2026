<div align="center">
  <img src="https://img.icons8.com/?size=256&id=t746nQoT1oFj&format=png" width="112" alt="Traveloop logo" />
  <h1>Traveloop</h1>
  <p><strong>Premium travel planning for Odoo 18 Community</strong></p>
  <p>Plan trips, build multi-city itineraries, manage budgets, pack smarter, journal the journey, and share polished public itineraries.</p>

  <p>
    <img src="https://img.shields.io/badge/Odoo-18.0-714B67?style=for-the-badge&logo=odoo&logoColor=white" alt="Odoo 18" />
    <img src="https://img.shields.io/badge/PostgreSQL-Relational%20Core-316192?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
    <img src="https://img.shields.io/badge/OWL-Interactive%20Dashboard-0F766E?style=for-the-badge" alt="OWL dashboard" />
    <img src="https://img.shields.io/badge/Docker-Local%20Stack-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  </p>
</div>

---

## Overview

Traveloop is a hackathon-ready but production-structured travel planning platform built as an Odoo 18 Community addon. The goal is to solve a common travel-product problem: planning is usually scattered across notes, spreadsheets, maps, chat threads, and booking emails.

Traveloop brings those workflows into a single product:

- trip planning
- itinerary building
- activity scheduling
- budget tracking
- packing management
- travel notes
- public sharing
- analytics dashboards

The solution is designed to impress both technically and visually:

- normalized relational data model
- Odoo-native security and access control
- OWL-powered dashboard
- responsive public website pages
- premium glassmorphism-inspired UI

## Problem Statement

Modern travelers need more than a list of destinations. They need a workspace that can:

- organize multi-city itineraries
- connect travel stops to activities and budgets
- keep operational details structured
- support collaboration and sharing
- provide an interface that feels like a travel startup, not a plain ERP form stack

Traveloop is the answer to that problem inside Odoo.

## Solution Summary

Traveloop is built around one central aggregate: the trip.

Each trip can contain:

- multiple itinerary stops
- multiple activities inside each stop
- budget lines and budget summaries
- packing checklist items
- travel notes
- public share links

This gives the platform strong relational integrity while keeping the product experience intuitive.

## Key Features

### Traveler Workspace

- Create, duplicate, and manage trips
- Assign trip type, dates, destination, owner, and collaborators
- Set trip visibility to private or public
- Track trip progress through lifecycle states

### Itinerary Builder

- Add multiple cities or stops to a trip
- Define arrival and departure dates
- Reorder stops with sequence handling
- Capture stay information and stop highlights
- Add activities to each stop with schedule, duration, status, and cost

### Budget Management

- Maintain estimated vs actual trip spend
- Store category-based budget lines
- Auto-summarize financial totals at trip level
- Highlight remaining budget and budget burn rate

### Packing System

- Manage trip-specific packing lists
- Use reusable packing templates
- Mark items packed or unpacked
- Track packing completion percentage

### Travel Journal

- Add trip notes and stop-specific notes
- Use rich text content
- Tag notes and control visibility
- Surface recent notes on the dashboard

### Public Sharing

- Generate token-based public itinerary links
- Regenerate share links securely
- Provide read-only public itinerary pages
- Allow authenticated users to copy a shared trip into their own workspace

### Analytics Dashboard

- OWL client action dashboard
- budget breakdown chart
- destination popularity chart
- trip summary cards
- packing progress visualization
- admin-facing high-level metrics

## Product Modules

The addon is split by domain inside a single installable module:

- `traveloop.trip`
- `traveloop.itinerary.stop`
- `traveloop.activity`
- `traveloop.city`
- `traveloop.budget`
- `traveloop.budget.line`
- `traveloop.packing.template`
- `traveloop.packing.template.line`
- `traveloop.packing.item`
- `traveloop.note`
- `traveloop.share.link`
- `traveloop.user.preference`

## Architecture

### Backend

- Odoo ORM models
- Python business logic
- computed fields
- SQL constraints
- Python validations
- record rules
- access control groups

### Frontend

- XML form, tree, kanban, and search views
- OWL dashboard client action
- SCSS-based premium UI styling
- Chart.js-based data visualization

### Website Layer

- public landing page at `/traveloop`
- public shared itinerary page at `/traveloop/share/<token>`
- copy-trip route for authenticated users

### Security

- traveler group
- trip manager group
- admin extension group
- ownership-aware record rules
- public access limited to explicit share routes

## Data Model

Core relational structure:

- one trip has many stops
- one stop has many activities
- one trip has many budget lines
- one trip has one budget summary
- one trip has many packing items
- one trip has many notes
- one trip has many share links
- one city can appear in many stops
- one user can own one preference profile

This structure supports strong reporting, extensibility, and clean future integrations.

## UI and UX Direction

Traveloop is intentionally styled as a premium travel SaaS product:

- glassmorphism-inspired panels
- travel gradients and atmospheric surfaces
- card-based analytics layout
- responsive website presentation
- bold dashboard hierarchy
- polished public itinerary experience

The backend is still Odoo-native, but the visual layer is designed to feel more like a startup product than a traditional back-office tool.

## Demo-Ready Highlights

If you are presenting this project to judges, the strongest flow is:

1. Open the dashboard
2. Show live trip metrics and charts
3. Open a trip with multiple itinerary stops
4. Show activities, budget lines, packing list, and notes
5. Generate or open the public share link
6. Show the public itinerary page
7. Copy the shared trip back into a user workspace

That sequence demonstrates:

- relational depth
- user experience quality
- backend + frontend integration
- real product thinking

## Folder Structure

```text
odoo 2026/
|- traveloop/
|  |- controllers/
|  |- data/
|  |- models/
|  |- security/
|  |- static/src/css/
|  |- static/src/js/
|  |- static/src/xml/
|  |- tests/
|  |- views/
|  |- __manifest__.py
|- docs/
|  |- TRAVELOOP_ARCHITECTURE.md
|- docker-compose.yml
|- odoo.conf
|- README.md
```

## Tech Stack

- Odoo 18 Community
- Python
- PostgreSQL
- OWL
- JavaScript
- XML views
- SCSS
- Docker Compose

## Local Setup

### Prerequisites

- Docker Desktop
- WSL2 on Windows
- Docker Compose support

### Start the Stack

```powershell
cd "C:\Users\tarun\OneDrive\Desktop\odoo 2026"
docker compose up -d
```

### Install the Module in Odoo

```powershell
docker compose exec web odoo -d traveloop_demo -i traveloop --db_host=db --db_user=odoo --db_password=myodoo --stop-after-init
docker compose restart web
```

### Open the Application

Open:

```text
http://localhost:8069
```

If Odoo asks for the master password, use:

```text
admin
```

### Odoo App Installation Path

Inside Odoo:

1. Login as administrator
2. Go to `Apps`
3. Remove the default `Apps` filter if needed
4. Search for `Traveloop`
5. Install the module

## Troubleshooting

If `http://localhost:8069` shows `ERR_CONNECTION_REFUSED`, the problem is usually host runtime setup, not application code.

Check these first:

- Docker Desktop is installed
- Docker Desktop is running
- WSL is enabled
- `docker compose up -d` completed successfully
- port `8069` is exposed by the `web` container

Useful commands:

```powershell
docker --version
docker compose ps
docker compose logs -f web
docker compose logs -f db
```

## Testing

Basic Odoo tests are included for:

- auto-creation of budget summary and share link
- applying packing templates
- linking budget lines to trip budget summaries

Test package:

- `traveloop/tests/test_traveloop.py`

## Documentation

Additional architecture notes are available in:

- [docs/TRAVELOOP_ARCHITECTURE.md](docs/TRAVELOOP_ARCHITECTURE.md)

## Why This Solution Is Strong

Traveloop is not just a collection of forms. It shows product thinking in three dimensions:

- data design: normalized and extensible domain model
- user experience: premium dashboard and public pages
- platform fit: proper Odoo models, views, security, website routes, and test scaffolding

That makes it credible both as a hackathon demo and as a foundation for a real product.

## Future Extensions

Strong next steps for the platform:

- AI itinerary recommendations
- weather API integration
- map integration
- hotel suggestion engine
- PDF itinerary export
- email sharing
- calendar sync
- reminder notifications

## Credits

Built as an Odoo 18 travel planning platform with a focus on:

- modular architecture
- relational database quality
- polished presentation
- demo-ready user experience
