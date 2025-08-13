# Configuration file for Smart Soil Monitor
# Centralized settings for easy management and customization

# =============================================================================
# API Configuration
# =============================================================================
API_CONFIG = {
    "BASE_URL": "https://your-api-domain.com",
    "ENDPOINT": "/get-data",
    "TIMEOUT": 30,
    "RETRY_ATTEMPTS": 3,
    "CACHE_TTL": 3,  # seconds
    "LOG_ENDPOINT": "/log"
}

# =============================================================================
# Sensor Configuration
# =============================================================================
SENSOR_CONFIG = {
    "MOISTURE_THRESHOLDS": {
        "VERY_DRY": 4095,
        "MOIST_MIN": 2400,
        "MOIST_MAX": 4094,
        "WET": 2400
    },
    "TEMPERATURE_RANGE": {
        "MIN": -10,
        "MAX": 50
    },
    "HUMIDITY_RANGE": {
        "MIN": 0,
        "MAX": 100
    },
    "UPDATE_INTERVAL": 1000  # milliseconds
}

# =============================================================================
# Machine Learning Model Configuration
# =============================================================================
ML_CONFIG = {
    "MODEL_FILES": {
        "PREDICTOR": "dashboard/plant_predictor.pkl",
        "LABEL_ENCODER": "dashboard/plant_label_encoder.pkl"
    },
    "TRAINING_DATA": "model/viability_data.csv",
    "FEATURES": ["Temperature", "Moisture", "Humidity"],
    "VIABILITY_THRESHOLD": 20.0,  # Minimum viability score to display
    "MODEL_TYPE": "RandomForestClassifier"
}

# =============================================================================
# Dashboard Configuration
# =============================================================================
DASHBOARD_CONFIG = {
    "PAGE_TITLE": "🌿 IoT Sensor Dashboard",
    "MAIN_TITLE": ":seedling: Smart Soil Monitor (Live Data)",
    "LAYOUT": "centered",
    "THEME": "light",
    "SIDEBAR_STATE": "expanded"
}

# =============================================================================
# Backend API Configuration
# =============================================================================
BACKEND_CONFIG = {
    "HOST": "0.0.0.0",
    "PORT": 5000,
    "DEBUG": False,
    "SECRET_KEY": "your_secret_key_here",
    "DATABASE": {
        "URI": "mysql://username:password@host/database_name",
        "TRACK_MODIFICATIONS": False
    },
    "ENDPOINTS": {
        "LOG_DATA": "/log",
        "GET_DATA": "/get-data",
        "ROOT": "/"
    }
}

# =============================================================================
# ESP32 Configuration
# =============================================================================
ESP32_CONFIG = {
    "SENSOR_PINS": {
        "MOISTURE": 34,
        "DHT": 5
    },
    "SENSOR_SETTINGS": {
        "MOISTURE_ATTENUATION": "ADC.ATTN_11DB",  # Full range: 0-3.3V
        "DHT_TYPE": "DHT11"
    },
    "THRESHOLDS": {
        "DRY": 4095,
        "WET": 2400
    },
    "NETWORK": {
        "SSID": "your_wifi_ssid",  # Replace with your WiFi SSID
        "PASSWORD": "your_wifi_password"  # Replace with your WiFi password
    },
    "MONITORING": {
        "INTERVAL": 10,  # seconds
        "RETRY_DELAY": 0.5
    }
}

# =============================================================================
# Visualization Configuration
# =============================================================================
VISUALIZATION_CONFIG = {
    "GAUGE_CHARTS": {
        "HUMIDITY": {
            "MIN": 0,
            "MAX": 100,
            "TITLE": "💧 Humidity (%)"
        },
        "MOISTURE": {
            "MIN": 2000,
            "MAX": 4095,
            "TITLE": "🪴 Moisture"
        }
    },
    "CHART_COLORS": {
        "HUMIDITY": "skyblue",
        "MOISTURE": "green",
        "TEMPERATURE": "red"
    },
    "CHART_HEIGHT": 400,
    "CHART_WIDTH": "100%"
}

# =============================================================================
# Data Processing Configuration
# =============================================================================
DATA_CONFIG = {
    "TIMESTAMP_COLUMN": "timestamp",
    "NUMERIC_COLUMNS": ["temperature", "humidity", "moisture"],
    "DATE_FORMAT": "%Y-%m-%d %H:%M:%S",
    "TIMEZONE": "UTC"
}

# =============================================================================
# Error Handling Configuration
# =============================================================================
ERROR_CONFIG = {
    "LOG_LEVEL": "INFO",
    "SHOW_ERRORS": True,
    "FALLBACK_DATA": True,
    "MAX_ERRORS": 5
}

# =============================================================================
# Development Configuration
# =============================================================================
DEV_CONFIG = {
    "DEBUG_MODE": False,
    "LOG_REQUESTS": True,
    "MOCK_DATA": False,
    "TEST_MODE": False
}

# =============================================================================
# Helper Functions
# =============================================================================
def get_api_url():
    """Get the complete API URL for fetching data"""
    return f"{API_CONFIG['BASE_URL']}{API_CONFIG['ENDPOINT']}"

def get_log_api_url():
    """Get the complete API URL for logging data"""
    return f"{API_CONFIG['BASE_URL']}{API_CONFIG['LOG_ENDPOINT']}"

def get_moisture_status(moisture_value):
    """Determine moisture status based on thresholds"""
    if moisture_value >= SENSOR_CONFIG["MOISTURE_THRESHOLDS"]["VERY_DRY"]:
        return "Very Dry 🌵"
    elif moisture_value <= SENSOR_CONFIG["MOISTURE_THRESHOLDS"]["WET"]:
        return "Wet 🌊"
    else:
        return "Moist 🌱"

def is_valid_sensor_data(temperature, humidity, moisture):
    """Validate sensor data ranges"""
    temp_valid = SENSOR_CONFIG["TEMPERATURE_RANGE"]["MIN"] <= temperature <= SENSOR_CONFIG["TEMPERATURE_RANGE"]["MAX"]
    humidity_valid = SENSOR_CONFIG["HUMIDITY_RANGE"]["MIN"] <= humidity <= SENSOR_CONFIG["HUMIDITY_RANGE"]["MAX"]
    moisture_valid = 0 <= moisture <= 5000  # Reasonable moisture range
    
    return temp_valid and humidity_valid and moisture_valid

def get_ml_model_files():
    """Get ML model file paths"""
    return {
        "predictor": ML_CONFIG["MODEL_FILES"]["PREDICTOR"],
        "encoder": ML_CONFIG["MODEL_FILES"]["LABEL_ENCODER"]
    }

def get_backend_config():
    """Get backend configuration"""
    return BACKEND_CONFIG

def get_esp32_config():
    """Get ESP32 configuration"""
    return ESP32_CONFIG

# =============================================================================
# Environment-specific Overrides
# =============================================================================
import os

# Override configurations based on environment variables
if os.getenv("ENVIRONMENT") == "production":
    DEV_CONFIG["DEBUG_MODE"] = False
    DEV_CONFIG["LOG_REQUESTS"] = False
    ERROR_CONFIG["LOG_LEVEL"] = "WARNING"

if os.getenv("MOCK_DATA") == "true":
    DEV_CONFIG["MOCK_DATA"] = True

# Security: Override sensitive configurations with environment variables
if os.getenv("DB_URI"):
    BACKEND_CONFIG["DATABASE"]["URI"] = os.getenv("DB_URI")

if os.getenv("SECRET_KEY"):
    BACKEND_CONFIG["SECRET_KEY"] = os.getenv("SECRET_KEY")

if os.getenv("API_BASE_URL"):
    API_CONFIG["BASE_URL"] = os.getenv("API_BASE_URL")

if os.getenv("WIFI_SSID"):
    ESP32_CONFIG["NETWORK"]["SSID"] = os.getenv("WIFI_SSID")

if os.getenv("WIFI_PASSWORD"):
    ESP32_CONFIG["NETWORK"]["PASSWORD"] = os.getenv("WIFI_PASSWORD")

if os.getenv("UPDATE_INTERVAL"):
    SENSOR_CONFIG["UPDATE_INTERVAL"] = int(os.getenv("UPDATE_INTERVAL"))
