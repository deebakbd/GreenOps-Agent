import os

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# Software Carbon Intensity (SCI) & GreenOps Thresholds
CARBON_BUDGET_G_CO2_PER_RUN = 500.0  # Threshold per pipeline run
COST_BUDGET_USD_PER_RUN = 15.0       # Cost limit per run
IDLE_CPU_THRESHOLD_PCT = 10.0        # Unused threshold for waste detection

# Available Regions with Current gCO2eq/kWh Grid Carbon Intensity
GRID_CARBON_INTENSITY = {
    "us-east-1": {"name": "N. Virginia (Coal/Gas heavy)", "intensity": 380},
    "us-west-2": {"name": "Oregon (Hydro mixed)", "intensity": 180},
    "eu-west-1": {"name": "Ireland (Gas/Wind mixed)", "intensity": 290},
    "eu-west-3": {"name": "Paris, France (Nuclear low-carbon)", "intensity": 55},
    "ap-southeast-1": {"name": "Singapore (Gas heavy)", "intensity": 395},
    "eu-north-1": {"name": "Stockholm (Hydro/Nuclear very low)", "intensity": 25},
}