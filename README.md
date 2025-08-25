# FHIR Facade Python Project

This project provides a basic FHIR facade API using FastAPI, SQLAlchemy, and Postgres. It includes Docker Compose for orchestration.

## Features
- FastAPI endpoints for FHIR Patient and Observation resources
- SQLAlchemy models and Postgres database
- Dockerized setup for easy development

## Usage
1. Build and start services:
   ```bash
   docker-compose up --build
   ```
2. API available at `http://localhost:8000`

## Endpoints
- `/Patient/{patient_id}`
- `/Observation/{observation_id}`

## Environment
- Python 3.11
- FastAPI
- SQLAlchemy
- Postgres 15

## Development
- Add more FHIR resources and business logic as needed.
