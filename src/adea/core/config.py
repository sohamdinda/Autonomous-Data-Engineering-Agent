"""
Central configuration module for ADEA.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Application settings
PROJECT_NAME = os.getenv("PROJECT_NAME", "ADEA")
VERSION = "0.1.0"
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# PostgreSQL settings
DATABASE_HOST = os.getenv("DATABASE_HOST", "localhost")
DATABASE_PORT = int(os.getenv("DATABASE_PORT", "5432"))
DATABASE_NAME = os.getenv("DATABASE_NAME", "adea")
DATABASE_USER = os.getenv("DATABASE_USER", "adea_user")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD", "")

# Gemini settings
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# Qdrant settings
QDRANT_HOST = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", "6333"))