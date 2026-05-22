# 🚀 CubeSat Telemetry System

A CubeSat telemetry simulation system built with:

- Python
- Flask
- PostgreSQL
- Grafana
- Docker & Docker Compose
- Debian Linux

The project simulates telemetry generation, database storage and real-time monitoring through Grafana dashboards.

---

# 📡 Features

✅ Telemetry API using Flask  
✅ PostgreSQL database integration  
✅ Real-time telemetry visualization with Grafana  
✅ Docker containerization  
✅ Persistent PostgreSQL storage  
✅ Automatic container restart policies  
✅ Linux-based deployment

---

# 🛰 Simulated Telemetry Data

The system generates:

- Temperature
- Battery level
- Altitude
- Velocity
- Timestamp

Example:

| Temperature | Battery | Altitude | Velocity |
|---|---|---|---|
| 25°C | 82% | 410 km | 27650 km/h |

---

# 🏗 Architecture

```text
Browser
   ↓
Flask Telemetry Server
   ↓
PostgreSQL Database
   ↓
Grafana Dashboard
