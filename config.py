
from pathlib import Path

# Project root 
ROOT_DIR = Path(__file__).resolve().parent

# Data directories 
DATA_DIR        = ROOT_DIR / "data"
RAW_DIR         = DATA_DIR / "raw"
INTERIM_DIR     = DATA_DIR / "interim"
PROCESSED_DIR   = DATA_DIR / "processed"

# Artifact directories 
MODELS_DIR      = ROOT_DIR / "Models"
REPORTS_DIR     = ROOT_DIR / "Reports"
FIGURES_DIR     = REPORTS_DIR / "figures"

# MLflow 
MLFLOW_DIR      = ROOT_DIR / "mlflow"
MLFLOW_URI      = f"file:///{MLFLOW_DIR}"          
EXPERIMENT_NAME = "used_car_price_v1"

# Model artifact 
MODEL_PATH      = MODELS_DIR / "arbitrage_model.pkl"

# Units and domain constants 
PRICE_UNIT      = "INR Lakhs"          # 1 lakh = 100,000 INR
INR_PER_LAKH    = 100_000

# Target column 
TARGET_COL      = "Price_Lakhs"

# Random seed for reproducibility 
RANDOM_SEED     = 42