# 🌿 Smart Soil Monitor - IoT Sensor Dashboard

A real-time IoT sensor dashboard that monitors soil conditions and provides intelligent plant recommendations using machine learning. Built with Streamlit, this application fetches live sensor data and predicts which plants are most suitable for the current environmental conditions.

## 🚀 Features

- **Real-time Sensor Monitoring**: Live data from IoT sensors including temperature, humidity, and soil moisture
- **Smart Plant Recommendations**: ML-powered predictions for suitable plants based on current conditions
- **Interactive Visualizations**: Gauge charts, trend graphs, and data tables using Plotly and Altair
- **Soil Status Interpretation**: Automatic interpretation of moisture levels (Very Dry, Moist, Wet)
- **Viability Scoring**: Percentage-based scoring system for plant suitability
- **Auto-refresh Dashboard**: Updates every second to show the latest sensor readings

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Backend**: Flask (Python)
- **Database**: MySQL
- **Hardware**: ESP32 with DHT11 and soil moisture sensors
- **Data Visualization**: Plotly, Altair
- **Machine Learning**: Scikit-learn (Random Forest Classifier)
- **Data Processing**: Pandas, NumPy
- **Model Persistence**: Joblib, Cloudpickle
- **Real-time Updates**: Streamlit Auto-refresh
- **API Integration**: HTTP requests to Flask backend

## 📁 Project Structure

```
smart-soil-monitor/
├── dashboard/             # Streamlit dashboard application
│   ├── app.py            # Main Streamlit application
│   ├── plant_predictor.pkl # Trained Random Forest model
│   └── plant_label_encoder.pkl # Label encoder for plant names
├── api/                   # Backend API server
│   └── main.py           # Flask API with database integration
├── esp32/                 # ESP32 microcontroller code
│   └── main.py           # Sensor reading and data transmission
├── model/                 # Machine learning model training
│   ├── model_create.py   # ML model training script
│   └── viability_data.csv # Training dataset
├── config.py              # Configuration file with all settings
├── env.example            # Environment variables template
├── .gitignore             # Git ignore file
├── venv/                  # Python virtual environment
└── README.md             # This file
```

## 🔧 Installation & Setup

### Prerequisites
- Python 3.7+
- pip
- MySQL database
- ESP32 development board
- DHT11 temperature and humidity sensor
- Soil moisture sensor
- Micro USB cable
- Breadboard and jumper wires

### ⚠️ Important: Configuration Setup
Before running the application, you must configure the following sensitive information in `config.py`:

1. **Database Connection**: Update `BACKEND_CONFIG["DATABASE"]["URI"]` with your MySQL connection string
2. **Secret Key**: Change `BACKEND_CONFIG["SECRET_KEY"]` to a secure random string
3. **API Domain**: Update `API_CONFIG["BASE_URL"]` with your actual API domain
4. **WiFi Credentials**: Set `ESP32_CONFIG["NETWORK"]["SSID"]` and `ESP32_CONFIG["NETWORK"]["PASSWORD"]`

**Never commit real credentials to version control!**

### 🔐 Environment Variables (Recommended)
For production deployments, use environment variables instead of hardcoded values:

```bash
export DB_URI="mysql://username:password@host/database"
export SECRET_KEY="your_secure_secret_key"
export API_BASE_URL="https://your-api-domain.com"
export WIFI_SSID="your_wifi_ssid"
export WIFI_PASSWORD="your_wifi_password"
```

The application will automatically use these environment variables if they are set.

**Template**: Copy `env.example` to `.env` and fill in your actual values.

### 1. Clone the Repository
```bash
git clone <repository-url>
cd smart-soil-monitor
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install streamlit pandas requests altair plotly streamlit-autorefresh joblib numpy scikit-learn cloudpickle
```

### 4. Run the Backend API
```bash
cd api
python main.py
```

The API server will start at `http://localhost:5000`

### 5. Configure ESP32
Update the WiFi credentials and API endpoint in `esp32/main.py`:
```python
SSID = "your_wifi_ssid"
PASSWORD = "your_wifi_password"
API_URL = "http://your_backend_url:5000/log"
```

### 6. Upload ESP32 Code
Use MicroPython or Arduino IDE to upload the code to your ESP32 board.

### 7. Run the Dashboard
```bash
cd dashboard
streamlit run app.py
```

The dashboard will open in your default web browser at `http://localhost:8501`

## 🔌 Hardware Setup

### ESP32 Pin Connections
- **DHT11 Sensor**: Connect to GPIO 5
- **Soil Moisture Sensor**: Connect to GPIO 34 (ADC)
- **Power**: 3.3V and GND

### Sensor Specifications
- **DHT11**: Temperature range -40°C to +80°C, Humidity range 0-100%
- **Soil Moisture Sensor**: Analog output, 0-4095 range (0 = very wet, 4095 = very dry)

### Wiring Diagram
```
ESP32          DHT11          
GPIO 5  -----> DATA
3.3V    -----> VCC
GND      -----> GND

ESP32          Soil Moisture
GPIO 34 -----> AOUT
3.3V    -----> VCC
GND      -----> GND
```

## 🎯 How It Works

### Data Flow
1. **Sensor Data Collection**: ESP32 with DHT11 and soil moisture sensors collect environmental data
2. **Data Transmission**: ESP32 sends data to Flask backend API via HTTP POST requests
3. **Data Storage**: Backend stores sensor data in MySQL database
4. **Dashboard Integration**: Streamlit dashboard fetches live data from Flask API
5. **Real-time Processing**: Data is processed and displayed with configurable refresh intervals
6. **ML Prediction**: Trained model predicts plant viability based on current conditions
7. **Visualization**: Interactive charts and metrics display the information

### Machine Learning Model
- **Algorithm**: Random Forest Classifier
- **Features**: Temperature (°C), Moisture (sensor values), Humidity (%)
- **Target**: Plant species with viability prediction
- **Training Data**: 10,000+  data points with various environmental conditions

### Sensor Data Interpretation
- **Moisture Levels**:
  - ≥4095: Very Dry 🌵
  - 2400-4094: Moist 🌱
  - ≤2400: Wet 🌊

## 📊 Dashboard Components

1. **Latest Sensor Readings**: Real-time temperature, humidity, and moisture values
2. **Soil Status**: Automatic interpretation of current moisture conditions
3. **Gauge Charts**: Visual representation of humidity and moisture levels
4. **Plant Recommendations**: ML-powered suggestions with viability scores
5. **Trend Visualization**: Time-series charts showing environmental changes
6. **Raw Data Table**: Complete dataset for detailed analysis

## 🤖 Machine Learning Model

The plant prediction model is trained on synthetic data that simulates various environmental conditions and their effects on different plant species. The model learns patterns between temperature, moisture, and humidity levels to predict which plants are most likely to thrive.

### Model Training
Run the training script to recreate the model:
```bash
cd model
python model_create.py
```

This will:
- Load the training data from `model/viability_data.csv`
- Train a Random Forest Classifier
- Save the trained model and label encoder to the dashboard directory
- Display model performance metrics

## 🌐 Configuration Management

All project settings are centralized in `config.py` for easy management:

- **API Configuration**: Endpoints, timeouts, and retry settings
- **Backend Configuration**: Database settings, server configuration
- **ESP32 Configuration**: Sensor pins, WiFi settings, monitoring intervals
- **Sensor Thresholds**: Moisture, temperature, and humidity ranges
- **ML Model Settings**: File paths, features, and thresholds
- **Dashboard Settings**: Titles, themes, and layout options
- **Visualization Options**: Chart colors, sizes, and ranges

### API Configuration
The dashboard fetches data from the Flask backend API. To modify the data source:

```python
# In config.py
API_CONFIG = {
    "BASE_URL": "https://hunterperry08.pythonanywhere.com",
    "ENDPOINT": "/get-data",
    "TIMEOUT": 30
}
```

### Backend Configuration
Configure the Flask backend server and database:

```python
# In config.py
BACKEND_CONFIG = {
    "HOST": "0.0.0.0",
    "PORT": 5000,
    "DATABASE": {
        "URI": "your_database_connection_string"
    }
}
```

### ESP32 Configuration
Configure the ESP32 sensor pins and WiFi settings:

```python
# In config.py
ESP32_CONFIG = {
    "SENSOR_PINS": {
        "MOISTURE": 34,
        "DHT": 5
    },
    "NETWORK": {
        "SSID": "your_wifi_ssid",
        "PASSWORD": "your_wifi_password"
    }
}
```

## 🚀 Deployment

### Local Development

#### Start Backend API
```bash
cd api
pip install flask flask-sqlalchemy
python main.py
```

#### Start Dashboard
```bash
cd dashboard
streamlit run app.py
```

### Production Deployment
The application can be deployed to:
- Streamlit Cloud
- Heroku
- AWS/GCP with Docker
- Any platform supporting Python web applications

## 📈 Customization

### Adding New Plant Types
1. Update the training data in `model/viability_data.csv`
2. Retrain the model using `model/model_create.py`
3. Restart the dashboard application

### Modifying Sensor Thresholds
Adjust moisture interpretation thresholds in `config.py`:
```python
SENSOR_CONFIG = {
    "MOISTURE_THRESHOLDS": {
        "VERY_DRY": 4095,
        "MOIST_MIN": 2400,
        "MOIST_MAX": 4094,
        "WET": 2400
    }
}
```

### Adding New Visualizations
The dashboard uses Plotly and Altair for charts. Add new visualizations by extending the existing chart components.

## 🔒 Security Considerations

### Sensitive Information
- **Never commit real credentials** to version control
- **Use environment variables** for production deployments
- **Rotate secrets regularly** (database passwords, API keys)
- **Secure your database** with proper access controls

### Best Practices
- Use strong, unique passwords for all services
- Enable HTTPS for production APIs
- Implement proper authentication for API endpoints
- Regularly update dependencies for security patches

## 🐛 Troubleshooting

### Common Issues
1. **No sensor data available**: Check API endpoint connectivity
2. **Model loading errors**: Ensure pickle files are in the correct directory
3. **Dependency issues**: Verify all packages are installed in the virtual environment

### Debug Mode
Enable Streamlit debug mode:
```bash
cd dashboard
streamlit run app.py --logger.level debug
```

Enable Flask debug mode:
```bash
cd api
export FLASK_ENV=development
python main.py
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Built with Streamlit for rapid web application development
- Powered by Flask for robust backend API development
- ESP32 integration for real-time sensor data collection
- Powered by scikit-learn for machine learning capabilities
- Visualizations enhanced with Plotly and Altair
- Real-time updates enabled by Streamlit Auto-refresh
- Database integration with MySQL for persistent data storage

---

**Dashboard powered by Streamlit, Altair, Plotly, and PythonAnywhere 🐍**

For questions or support, please open an issue in the repository.
