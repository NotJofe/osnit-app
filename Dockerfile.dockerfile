FROM python:3.12-slim

# System dependencies: git (required for tool installation), curl
RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl \
    && rm -rf /var/lib/apt/lists/*

# Install pipx and OSINT tools (isolated environments, no system Python pollution)
RUN pip install --no-cache-dir pipx \
    && pipx install sherlock-project \
    && pipx install maigret

# Add pipx tool path to PATH
ENV PATH="/root/.local/bin:$PATH"

WORKDIR /app

# Install Python dependencies for the backend
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project code
COPY backend/ ./backend/
COPY frontend/ ./frontend/

# Create data directory (SQLite persistence)
RUN mkdir -p /app/data

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]