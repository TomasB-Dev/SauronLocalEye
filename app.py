from src.routes.WifiScan import WifiScan
from src.routes.frontRoutes import frontRoutes
from src.routes.MovementScan import movementScanRouter
from flask import Flask
import sqlite3
db = sqlite3.connect("Eye.db")
dbcursor = db.cursor()
dbcursor.execute("""
CREATE TABLE IF NOT EXISTS wifi_scan (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ssid TEXT NOT NULL,
    rssi TEXT,
    bssid TEXT,
    channel INTEGER,
    security TEXT,
    fecha_creacion TEXT DEFAULT CURRENT_TIMESTAMP
)
""")

db.commit()
db.close()
app = Flask(__name__)

movementScanRouter(app)
WifiScan(app)
frontRoutes(app)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)