from machine import Pin, ADC
import dht
import urequests
import time
import network

class SmartSoilMonitor:
    def __init__(self, ssid, password, api_url, moisture_pin=34, dht_pin=5):
        self.ssid = ssid
        self.password = password
        self.api_url = api_url

        # Setup Soil Moisture Sensor
        self.moisture_sensor = ADC(Pin(moisture_pin))
        self.moisture_sensor.atten(ADC.ATTN_11DB)  # Full range: 0-3.3V

        # Moisture thresholds
        self.DRY_THRESHOLD = 4095
        self.WET_THRESHOLD = 2400

        # Setup DHT Sensor
        self.dht_sensor = dht.DHT11(Pin(dht_pin))

    def connect_wifi(self):
        wlan = network.WLAN(network.STA_IF)
        wlan.active(True)
        if not wlan.isconnected():
            print("Connecting to Wi-Fi...")
            wlan.connect(self.ssid, self.password)
            while not wlan.isconnected():
                time.sleep(0.5)
        print("Connected to Wi-Fi:", wlan.ifconfig())

    def read_moisture(self):
        value = self.moisture_sensor.read()
        return value

    def read_dht(self):
        try:
            self.dht_sensor.measure()
            temp = self.dht_sensor.temperature()
            humidity = self.dht_sensor.humidity()
            return temp, humidity
        except OSError as e:
            print("Failed to read from DHT22 sensor:", e)
            return None, None

    def send_data(self, moisture, temp, humidity):
        try:
            data = {
                "moisture": moisture,
                "temperature": temp,
                "humidity": humidity
            }
            headers = {"Content-Type": "application/json"}
            response = urequests.post(self.api_url, json=data, headers=headers)
            print(" Data sent to server:", response.status_code)
            response.close()
        except Exception as e:
            print("Failed to send data:", e)

    def display_readings(self):
        moisture_value, soil_status = self.read_moisture()
        temp, humidity = self.read_dht()

        print("Soil Moisture:", moisture_value)
        if temp is not None and humidity is not None:
            print(" Temperature:", temp, "°C |  Humidity:", humidity, "%")
        print("-" * 40)


    def start_monitoring(self, interval=10):
        self.connect_wifi()
        while True:
            temperature_readings,humidity_readings=self.read_dht()
            moisture_level=self.read_moisture()
            send_data(moisture_level,temperature_readings,humidity_readings)
            time.sleep(interval)

# === Usage ===
if __name__ == "__main__":
    SSID = "SSID"
    PASSWORD = "PASSWORD"
    API_URL = "" # Replace with your actual endpoint

    #
    monitor = SmartSoilMonitor(SSID, PASSWORD, API_URL)
    monitor.connect_wifi()
    moisture=monitor.read_moisture()
    temp,humidity=monitor.read_dht()
    monitor.send_data(moisture,temp,humidity)
    #monitor.start_monitoring()

