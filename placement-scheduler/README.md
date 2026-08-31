# Placement Scheduler

A modern React + FastAPI application for automated placement interview scheduling with intelligent disruption handling.

## Features

- ✅ Automated interview scheduling using constraint satisfaction algorithms
- ✅ 4 disruption handling scenarios (company delay, panel unavailable, student withdrawal, room unavailable)
- ✅ Real-time dashboard with KPIs
- ✅ Full schedule management and visibility
- ✅ Company, student, and room management views
- ✅ Production-ready with Docker support

## Tech Stack

- **Frontend:** React 19 + Vite + Tailwind CSS + React Router
- **Backend:** FastAPI + Uvicorn + Pydantic
- **Deployment:** Docker + Docker Compose

## Local Development Setup

### Prerequisites

- Node.js 18+ and npm
- Python 3.11+
- Git

### 1. Clone and Install

```bash
git clone <repository>
cd placement-scheduler

# Install frontend dependencies
npm install

# Install backend dependencies
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cd ..
```

### 2. Setup Environment Variables

```bash
# Create .env file in root directory (already created)
# VITE_API_URL=http://localhost:8000
```

### 3. Generate Schedule (First Time)

```bash
cd backend
python scheduler_v2.py
cd ..
```

This generates the initial `schedule_v2.json` with ~2,800 scheduled interviews.

### 4. Run Backend

```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn main:app --reload
```

Backend will be available at: `http://localhost:8000`

API health check: `http://localhost:8000/api/health`

### 5. Run Frontend (in new terminal)

```bash
npm run dev
```

Frontend will be available at: `http://localhost:5173`

### 6. Access the Application

Open http://localhost:5173 in your browser

**Navigation:**
- **Dashboard** - Overview, recent interviews, alerts
- **Schedule** - Full schedule view with search
- **Companies** - All participating companies
- **Students** - All registered students
- **Rooms** - Interview room inventory
- **Replanning** - Handle disruptions (delays, withdrawals, etc.)

## Docker Deployment

### Build and Run with Docker Compose

```bash
# Build images
docker-compose build

# Start services
docker-compose up

# Stop services
docker-compose down
```

Services will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000

### Production Docker Build

```bash
# Build image
docker build -t placement-scheduler:latest .

# Run container
docker run -p 8000:8000 -p 3000:3000 \
  -e CORS_ORIGINS=https://yourdomain.com \
  -e VITE_API_URL=https://api.yourdomain.com \
  placement-scheduler:latest
```

## Project Structure

```
placement-scheduler/
├── src/                          # React frontend
│   ├── pages/                    # Route pages (Dashboard, Schedule, etc.)
│   ├── services/                 # API service layer
│   ├── App.jsx                   # Router setup
│   └── main.jsx                  # Entry point
│
├── backend/                      # FastAPI backend
│   ├── data/                     # Data files (JSON)
│   │   ├── placement_data.json   # Source data (35 companies, 800 students, 20 rooms)
│   │   ├── schedule_v2.json      # Current schedule
│   │   └── replanned_schedule.json
│   ├── main.py                   # FastAPI application
│   ├── scheduler_v2.py           # Scheduling algorithm
│   ├── replanner.py              # Disruption handling
│   └── requirements.txt          # Python dependencies
│
├── Dockerfile                    # Container image definition
├── docker-compose.yml            # Multi-container setup
├── .env                          # Environment variables (local dev)
├── .env.example                  # Environment template
└── README.md                     # This file
```

## API Endpoints

### Core Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| `GET` | `/` | Root health check |
| `GET` | `/api/health` | Service status |
| `GET` | `/api/stats` | Dashboard KPIs |
| `GET` | `/api/companies` | List all companies |
| `GET` | `/api/students` | List all students |
| `GET` | `/api/rooms` | List all rooms |
| `GET` | `/api/schedule` | Full schedule + unscheduled |
| `GET` | `/api/schedule/recent` | Recent 20 interviews |
| `POST` | `/api/replan` | Handle disruptions |
| `GET` | `/api/replan/result` | Latest replan result |

## Scheduling Algorithm

The scheduler uses a constraint satisfaction approach:

1. **Request Ordering** - Prioritize by company priority and student scarcity
2. **Time Slot Generation** - Create 10-minute intervals across 4 days
3. **Resource Availability Check** - Verify student, panel, and room availability
4. **Load Balancing** - Assign least-used room and panel
5. **Booking Registration** - Track all bookings
6. **Fallback** - Mark as unscheduled if no slot found

**Performance:**
- Input: 35 companies, 800 students, 20 rooms
- Output: ~2,800 scheduled interviews
- Success Rate: ~94-96%

## Development Scripts

```bash
# Frontend development
npm run dev      # Start dev server
npm run build    # Build for production
npm run lint     # Run ESLint
npm run preview  # Preview production build

# Backend validation
cd backend
python scheduler_v2.py      # Generate schedule
python validator.py         # Validate schedule
python replan_validator.py  # Validate replan logic
python analytics.py         # Analyze results
```

## Environment Variables

### Frontend (.env)
```
VITE_API_URL=http://localhost:8000
```

### Backend (CORS_ORIGINS)
```
CORS_ORIGINS=http://localhost:5173
```

For production:
```
CORS_ORIGINS=https://yourdomain.com
VITE_API_URL=https://api.yourdomain.com
```

## Troubleshooting

### Backend doesn't start
```bash
cd backend
python scheduler_v2.py  # Ensure data files exist
```

### CORS errors
- Check `CORS_ORIGINS` environment variable
- Ensure backend is running on correct port
- Verify `VITE_API_URL` in frontend

### Port already in use
```bash
# Backend on different port
uvicorn main:app --port 8001

# Frontend on different port
npm run dev -- --port 5174
```

## Production Deployment

### With Docker (Recommended)

```bash
docker build -t placement-scheduler:latest .
docker run -p 80:3000 -p 8000:8000 \
  -e CORS_ORIGINS=https://yourdomain.com \
  placement-scheduler:latest
```

### Manual Deployment

1. Build frontend:
   ```bash
   npm run build
   ```

2. Run backend:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

3. Serve frontend with your web server (Nginx, Apache, etc.)

## License

[Your License Here]
