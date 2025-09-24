# Docker ETL Pipeline Assignment

A complete ETL (Extract, Transform, Load) pipeline using Docker containers with PostgreSQL database.

## Components

### 1. ETL Pipeline (`etl_pipeline.py`)
- **Extract**: Creates sample employee data
- **Transform**: Adds salary grades and age groups, cleans names
- **Load**: Inserts data into PostgreSQL database

### 2. Database Container
- PostgreSQL 13 with custom database and user
- Isolated container with health checks
- Persistent data storage

### 3. Docker Networking
- Custom bridge network (`etl-network`)
- Secure container-to-container communication
- Database accessible only within network

## Prerequisites

- Docker installed and running
- Docker Compose installed
- Bash shell access

### Steps

1. **Clean existing containers**:
   ```bash
   docker-compose down --volumes --remove-orphans
   ```

2. **Build ETL container**:
   ```bash
   docker-compose build
   ```

3. **Start database**:
   ```bash
   docker-compose up -d postgres-db
   ```

4. **Run ETL pipeline**:
   ```bash
   docker-compose up etl-pipeline
   ```

5. **Verify results**:
   ```bash
   docker exec postgres-db psql -U etl_user -d etl_db -c "SELECT * FROM employees;"
   ```

## Configuration

### Database Settings
- Host: `postgres-db`
- Database: `etl_db`
- User: `etl_user`
- Password: `etl_pass`
- Port: `5432`

### Environment Variables
All database connection parameters can be overridden via environment variables in the ETL container.

## Data Flow

1. **Extract**: Generate sample employee data (5 records)
2. **Transform**: 
   - Add salary grade (High/Low based on >60k threshold)
   - Add age group (Senior/Junior based on >30 threshold)
   - Convert names to uppercase
3. **Load**: Insert transformed data into `employees` table

## Troubleshooting

### Container Issues
```bash
# View logs
docker-compose logs etl-pipeline
docker-compose logs postgres-db

# Restart services
docker-compose restart
```

### Database Connection
```bash
# Connect to database manually
docker exec -it postgres-db psql -U etl_user -d etl_db
```

### Clean Reset
```bash
docker-compose down --volumes --remove-orphans
docker system prune -f
```

## Expected Output

The pipeline will create an `employees` table with the following structure:
- `id`: Employee ID
- `name`: Employee name (uppercase)
- `age`: Employee age
- `salary`: Employee salary
- `department`: Department name
- `salary_grade`: High/Low classification
- `age_group`: Senior/Junior classification

