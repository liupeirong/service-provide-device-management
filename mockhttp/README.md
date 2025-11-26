# Simple Timeseries REST API

Mock HTTP server that returns randomly generated timeseries data for testing purposes.

## What This Demonstrates

This example shows how to:

- Create a minimal HTTP server using Python standard library
- Return JSON data from a REST API endpoint
- Generate random data for testing purposes
- Handle HTTP GET requests without frameworks

**Key Learning**: You don't need Flask, FastAPI, or other frameworks to create a simple REST API - Python's built-in `http.server` module is sufficient for testing and demonstrations.

## Prerequisites

- **Python 3.8 or higher** - Check version: `python --version` or `python3 --version`
- **No additional packages required** - Uses only Python standard library

## Quick Start (3 Steps)

### 1. Navigate to the mockhttp directory

```bash
cd mockhttp
```

### 2. Start the server

**Windows:**

```cmd
python server.py
```

**Linux/macOS:**

```bash
python3 server.py
```

You should see:

```text
Server running at http://localhost:<port>
Press Ctrl+C to stop
```

### 3. Test the API

**Option A: Using your web browser**

Open: <http://localhost:<port>/data>

You'll see JSON data with 10 sensor readings.

**Option B: Using curl (command line)**

```bash
curl http://localhost:<port>/data
```

**Option C: Using PowerShell (Windows)**

```powershell
Invoke-WebRequest -Uri http://localhost:<port>/data | Select-Object -ExpandProperty Content
```

## Expected Output

Each request returns a JSON array with 10 data points:

```json
[
  {
    "name": "temperature",
    "value": 22.18,
    "timestamp": "2025-11-21T10:30:00.123456"
  },
  {
    "name": "battery",
    "value": 76.54,
    "timestamp": "2025-11-21T10:30:00.123457"
  }
  ... 8 more items ...
]
```

**Key Characteristics:**

- Exactly 10 items per response
- Alternating `temperature` and `battery` sensors
- Random `value` on each request (different every time!)
- Current timestamp in ISO 8601 format
- Temperature values typically 15-35 (degrees Celsius)
- Battery values typically 0-100 (percentage)

## Stopping the Server

Press `Ctrl+C` in the terminal where the server is running.

## Troubleshooting

### Problem: "Port 8000 is already in use"

**Solution 1:** Stop the other application using port 8000

**Solution 2:** Change the port in `server.py`:

```python
PORT = 8080  # Change from 8000 to 8080
```

Then access at: <http://localhost:8080/data>

### Problem: "python: command not found"

**Cause:** Python not installed or not in PATH

**Solutions:**

- Try `python3` instead of `python`
- Install Python from [python.org](https://www.python.org/downloads/)
- On Windows, re-run Python installer and check "Add to PATH"

### Problem: "ModuleNotFoundError" or import errors

**Cause:** You're using Python 2.x instead of Python 3.x

**Solution:** Use `python3` command explicitly:

```bash
python3 server.py
```

### Problem: Cannot access from browser

**Check:**

1. Server is running (you see "Server running at..." message)
2. You're accessing the correct URL: <http://localhost:8000/data>
3. The path is `/data` (not `/` or other paths)

### Problem: 404 Not Found

**Cause:** Accessing wrong path

**Solution:** Use `/data` endpoint: <http://localhost:8000/data>

(The root path `/` is not implemented)

## API Reference

| Method | Path | Description | Response |
|--------|------|-------------|----------|
| GET | `/data` | Get 10 random timeseries data points | JSON array |
| * | (any other) | Not found | 404 error |

**Response Format:**

- Content-Type: `application/json`
- Status Code: `200 OK`
- Body: Array of 10 objects with `name`, `value`, `timestamp` fields

## Limitations (By Design)

This is a **demonstration/testing tool**, not production-ready:

- ❌ No authentication or authorization
- ❌ No HTTPS/SSL
- ❌ No rate limiting
- ❌ No request validation
- ❌ Single-threaded (not for concurrent users)
- ❌ No logging (besides startup message)

For production use, consider FastAPI, Flask, or Django REST Framework.
