# Locust API Tests

This is a test project to learn Locust by performing load and stress testing on an API.
It simulates user traffic and measures API performance under load.

---

## Project Overview

This repository contains:

```
flask-locust-test/
├── app.py            # Minimal Flask API
├── locustfile.py     # Locust load test definition
└── README.md
```

---

## Requirements

- Python 3.9+
- Flask
- Locust

## Running the API

Start your Flask API:

```bash
python3 app.py
```

The API will run at:  
[http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## Running Locust (Web Interface)

In another terminal, run:

```bash
locust
```

This will start a web interface at:  
[http://localhost:8089](http://localhost:8089)

In the interface:

1. Enter **Number of users** (e.g. `10`)
2. Enter **Ramp up** (e.g. `1`)
3. Click **Enter Host:** http://127.0.0.1:5000
4. Click **Start**

---

## References

- [Locust Documentation](https://docs.locust.io/)
- [Flask Documentation](https://flask.palletsprojects.com/)
