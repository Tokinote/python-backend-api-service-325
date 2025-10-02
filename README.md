# python-backend api service-325

A high-performance Python backend API service project demonstrating Python best practices.
It provides core functionality for a modern web API with auto-generated Swagger documentation.

## Installation

Requires Python 3.9+. It is recommended to use a virtual environment.

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

## Usage

Run the application locally using Uvicorn:

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Once running, you can access the interactive API documentation at:
http://localhost:8000/docs
