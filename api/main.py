from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Configure your database URI
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://hunterperry08:clement21@hunterperry08.mysql.pythonanywhere-services.com/hunterperry08$test'
app.config["SECRET_KEY"] = "cunFiesta112121"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Define the sensor data model
class SensorData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    temperature = db.Column(db.Float)
    humidity = db.Column(db.Float)
    moisture = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, temperature, humidity, moisture):
        self.temperature = temperature
        self.humidity = humidity
        self.moisture = moisture

with app.app_context():
    db.create_all()

@app.route('/log', methods=['POST'])
def log_data():
    data = request.json
    temperature = data.get('temperature')
    humidity = data.get('humidity')
    moisture = data.get('moisture')

    if temperature is None:
        return jsonify({'error': 'temperature is required'}), 400
    if humidity is None:
        return jsonify({'error': 'humidity is required'}), 400
    if moisture is None:
        return jsonify({'error': 'moisture is required'}), 400

    new_data = SensorData(
        temperature=temperature,
        humidity=humidity,
        moisture=moisture
    )
    db.session.add(new_data)
    db.session.commit()

    return jsonify({'message': 'Data logged successfully'}), 200


@app.route('/get-data', methods=['GET'])
def get_data():
    data = SensorData.query.order_by(SensorData.id.desc()).limit(100).all()
    result = [{
        "temperature": d.temperature,
        "humidity": d.humidity,
        "moisture": d.moisture,
        "timestamp": d.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
        "id": d.id
    } for d in reversed(data)]  # reverse to show oldest first
    return jsonify(result)


@app.route('/')
def hello_world():
    return 'Hello from IoT!'

if __name__ == '__main__':
    app.run()
