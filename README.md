# Unit Personnel Management System

A REST API for managing soldiers in a military unit, built with FastAPI and Python.

---

## Project Structure

```
Unit_managment_system/
│
├── main.py               # FastAPI app and all CRUD endpoints
├── utils/
│   ├── i_o.py            # JSON file read/write operations
│   └── helper.py         # Pydantic models and helper functions (search, ID mapping)
├── logger_config.py      # Logger setup (StreamHandler + FileHandler)
├── soldiers.json         # Data storage - list of all soldiers
├── system.log            # Log file - records all system events
├── requirments.txt       # Project dependencies
└── README.md
```

---

## Endpoints

| Method | Path | Action | Response Code |
|--------|------|--------|---------------|
| GET | `/soldiers` | Get all soldiers | 200 |
| GET | `/soldiers/{id}` | Get soldier by ID | 200 / 404 |
| POST | `/soldiers` | Add a new soldier | 201 |
| PUT | `/soldiers/{id}` | Update an existing soldier | 200 / 404 |
| DELETE | `/soldiers/{id}` | Delete a soldier | 200 / 404 |

All endpoints are available via Swagger UI at `/docs`.

---

## Data Model

Each soldier is represented as a JSON object with the following fields:

```json
{
  "id": 1,
  "full_name": "John Cohen",
  "personal_number": "7234561",
  "rank": "Private",
  "phone": "050-1234567"
}
```

---

## Installation & Running

**Install dependencies:**

```bash
pip install -r requirments.txt
```

**Run the server:**

```bash
uvicorn main:app --reload
```

The server will be available at `http://127.0.0.1:8000`.  
Swagger docs at `http://127.0.0.1:8000/docs`.

---

## Notes

**Data model:** The soldier model was built using Pydantic's `BaseModel`, which provides automatic input validation on POST and PUT requests. Two separate models are used — `NewSoldier` (includes `id`) for creation and `UpdateSoldier` (without `id`) for updates.

**ID management:** IDs are provided by the client when adding a soldier. Before inserting, the system checks for duplicates using the `ids_mapping` helper function. If the ID already exists, a `409 Conflict` is returned.

**Challenges:** One challenge was handling file-level errors (missing file, corrupted JSON, permission issues) gracefully without crashing the server. This was solved using FastAPI's `exception_handler` decorators that catch OS/JSON errors and return proper HTTP 500 responses.

**Logging:** All events are logged with timestamp and severity level to both the console and `system.log`, using Python's built-in `logging` module with `StreamHandler` and `FileHandler`.
