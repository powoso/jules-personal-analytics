from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .mock_data import generate_data
from .analytics import calculate_correlations
from .insights import generate_insights

app = FastAPI()

# Configure CORS
origins = [
    "http://localhost:5173",  # Vite default
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/dashboard")
def get_dashboard_data():
    # 1. Get raw time-series data
    data = generate_data(days=30)

    # 2. Calculate correlations
    # We pass the list of dicts directly, analytics module handles DataFrame conversion
    correlations = calculate_correlations(data)

    # 3. Generate insights
    insights = generate_insights(data, correlations)

    return {
        "data": data,
        "correlations": correlations,
        "insights": insights
    }

@app.get("/")
def read_root():
    return {"message": "Personal Analytics Backend Running"}
