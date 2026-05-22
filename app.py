from flask import Flask
import psycopg2
import random

app = Flask(__name__)

def save_data(temperature, battery, altitude, velocity):
    conn = psycopg2.connect(
        host="postgres",
        database="telemetry",
        user="user",
        password="123"
    )

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO satellite_data
        (temperature, battery, altitude, velocity)
        VALUES (%s, %s, %s, %s)
        """,
        (temperature, battery, altitude, velocity)
    )

    conn.commit()
    cur.close()
    conn.close()

style = """
<style>
    body {
        background-color: #0b1020;
        color: white;
        font-family: Arial;
        text-align: center;
        padding-top: 50px;
    }

    h1 {
        color: #00ffcc;
        font-size: 45px;
    }

    .card {
        background: #141b34;
        width: 400px;
        margin: 40px auto;
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 0 20px #00ffcc;
    }

    .value {
        font-size: 50px;
        color: #1e90ff;
        margin: 20px;
    }

    a {
        display: block;
        width: 300px;
        margin: 20px auto;
        padding: 15px;
        background: #1e90ff;
        color: white;
        text-decoration: none;
        font-size: 22px;
        border-radius: 10px;
    }

    a:hover {
        background: #00ffcc;
        color: black;
    }
</style>
"""

def page(title, value, unit):
    return f"""
    <html>
    <head>
        <title>{title}</title>
        {style}
    </head>
    <body>
        <h1>{title}</h1>

        <div class="card">
            <div class="value">{value} {unit}</div>
        </div>

        <a href="/">Back to Home</a>
    </body>
    </html>
    """

@app.route("/")
def home():
    return f"""
    <html>
    <head>
        <title>CubeSat Telemetry</title>
        {style}
    </head>
    <body>
        <h1>CubeSat Telemetry Server</h1>

        <a href="/temperature">Temperature</a>
        <a href="/battery">Battery</a>
        <a href="/altitude">Altitude</a>
        <a href="/velocity">Velocity</a>
        <a href="/all">All Telemetry</a>
    </body>
    </html>
    """

@app.route("/temperature")
def temperature():
    temp = random.randint(-20, 40)
    save_data(temp, 0, 0, 0)
    return page("Temperature", temp, "°C")

@app.route("/battery")
def battery():
    bat = random.randint(0, 100)
    save_data(0, bat, 0, 0)
    return page("Battery", bat, "%")

@app.route("/altitude")
def altitude():
    alt = random.randint(350, 450)
    save_data(0, 0, alt, 0)
    return page("Altitude", alt, "km")

@app.route("/velocity")
def velocity():
    vel = random.randint(26000, 29000)
    save_data(0, 0, 0, vel)
    return page("Velocity", vel, "km/h")

@app.route("/all")
def all_data():
    temp = random.randint(-20, 40)
    bat = random.randint(0, 100)
    alt = random.randint(350, 450)
    vel = random.randint(26000, 29000)

    save_data(temp, bat, alt, vel)

    return f"""
    <html>
    <head>
        <title>All Telemetry</title>
        {style}
    </head>
    <body>
        <h1>All Telemetry Data</h1>

        <div class="card">
            <p>Satellite: CubeSat-1</p>
            <p>Temperature: {temp} °C</p>
            <p>Battery: {bat} %</p>
            <p>Altitude: {alt} km</p>
            <p>Velocity: {vel} km/h</p>
            <p>Status: OK</p>
        </div>

        <a href="/">Back to Home</a>
    </body>
    </html>
    """

app.run(host="0.0.0.0", port=5000)
