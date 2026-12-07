# Equipment Rental Management (ERM)

A Flask REST API and HTML web UI for tracking equipment, renters, and rentals, containerized with Docker and verified with Playwright end-to-end (E2E) tests. Data is stored **in memory** (plain Python objects, no database) and is reset every time the app restarts.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

The app runs at `http://localhost:5000` (or `http://127.0.0.1:5000`).

## Web UI

Open `http://localhost:5000/` in a browser for a basic HTML front end (plain forms and tables, no JavaScript) to add/delete equipment and renters, and check equipment in/out:

| Page | Path |
|---|---|
| Home | `/` |
| Equipment | `/ui/equipment` |
| Renters | `/ui/renters` |
| Rentals | `/ui/rentals` |

This UI calls the same in-memory store as the JSON API below.

## Entities

- **Equipment**: `id, name, category, total_units, available_units`
- **Renter**: `id, name, email, membership_date`
- **Rental**: `id, equipment_id, renter_id, rental_date, due_date, return_date`

## JSON API Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/equipment` | List all equipment |
| POST | `/equipment` | Add an equipment item |
| GET | `/equipment/<id>` | Get one equipment item |
| PUT | `/equipment/<id>` | Update an equipment item |
| DELETE | `/equipment/<id>` | Delete an equipment item |
| GET | `/renters` | List all renters |
| POST | `/renters` | Create a renter |
| GET | `/renters/<id>` | Get one renter |
| PUT | `/renters/<id>` | Update a renter |
| DELETE | `/renters/<id>` | Delete a renter |
| POST | `/rentals` | Check out equipment (`equipment_id`, `renter_id`) |
| PUT | `/rentals/<id>/return` | Return rented equipment |
| GET | `/rentals?renter_id=&equipment_id=` | Look up rentals |
| GET | `/rentals/overdue` | Report unreturned rentals whose due date is before today |
| POST | `/rentals/<id>/return-reminder` | Attempt to send the renter a return reminder for an active rental |

## Docker Containerization

### Build & Run Locally
From `equipment-rental-management/`:

```bash
docker build -t cisc327-a4 .
docker run --rm -p 5000:5000 cisc327-a4
```

### Docker Hub Image
Public image repository: `https://hub.docker.com/r/garvellial/cisc327-a4` (`garvellial/cisc327-a4:latest`)

```bash
docker pull garvellial/cisc327-a4:latest
docker run --rm -p 5000:5000 garvellial/cisc327-a4:latest
```

Victor's docker repo: `https://hub.docker.com/r/magvic777/cisc327-a4`
```bash
docker pull magvic777/cisc327-a4:latest
docker run --rm -p 5000:5000 magvic777/cisc327-a4:latest
```

## Tests

### Unit & Integration Tests
```bash
python -m pytest -v --cov=app --cov-report term-missing
```

### Playwright E2E Tests (Against Docker Container)
Install Playwright and Chromium in your virtual environment if not already installed:

```bash
pip install playwright pytest-playwright
python -m playwright install chromium
```

Start the container in one terminal:

```bash
docker run --rm -p 5000:5000 cisc327-a4
```

In a second terminal (with `.venv` activated), run the E2E tests:

```bash
python -m pytest tests/e2e -v --headed
```