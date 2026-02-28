# Unified Dockerfile for Open Source Deployment (Vercel/Render/HuggingFace)

# --- 🎨 Frontend Build Stage ---
FROM node:18-alpine AS frontend-builder
WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# --- 🧠 Backend and Runtime Stage ---
FROM python:3.10-slim
WORKDIR /app

# Install system utilities
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/cache/*

# Backend dependencies
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install aiofiles

# Copy Backend Code
COPY backend/ .

# 🔥 Copy Built Frontend into Backend (Unified App)
COPY --from=frontend-builder /frontend/dist ./frontend/dist

# Initialize demo data for first run
RUN python -m app.data.demo_data

# Set required env vars
ENV PORT=8000
EXPOSE 8000

# Start unified app (FastAPI will serve the frontend)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
