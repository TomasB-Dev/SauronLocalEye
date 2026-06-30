from flask import render_template,redirect,url_for, session ,request, jsonify
from src.models.Wifi import Wifi
import sqlite3
def frontRoutes(app):
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/RouterDistance')

    def RouterDistance():
        conn = sqlite3.connect("Eye.db")
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM wifi_scan")
        rows = cursor.fetchall()

        conn.close()

        wifis = [
            Wifi(
                row["id"],
                row["ssid"],
                row["rssi"],
                row["bssid"],
                row["channel"],
                row["security"],
                row["fecha_creacion"]
            )
            for row in rows
        ]

        return render_template("wifis.html", wifis=wifis)
    

    @app.route('/Wifis')

    def WifiInfo():
        return render_template("wifis.html")
    