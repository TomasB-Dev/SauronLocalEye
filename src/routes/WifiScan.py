from flask import render_template, url_for, request,  redirect, session
import sqlite3

def WifiScan(app):
    
    @app.route('/WifiScan',methods=['POST'])
    
    
    def GetWifis():
        db = sqlite3.connect("Eye.db")
        ssid = request.form['ssid']
        rssi = request.form['rssi']
        bssid = request.form['bssid']
        channel = request.form['channel']
        security = request.form['security']
        cursor = db.cursor()
        cursor.execute("""
INSERT INTO wifi_scan (ssid, rssi, bssid, channel, security)
VALUES (?, ?, ?, ?, ?)
""", (ssid, rssi, bssid, channel, security))

        db.commit()
        db.close()

        return "200"
    @app.route('/WifiUpdate',methods=['POST'])
    def updateWifis():
        db = sqlite3.connect("Eye.db")
        ssid = request.form['ssid']
        rssi = request.form['rssi']
        bssid = request.form['bssid']
        channel = request.form['channel']
        security = request.form['security']
        cursor = db.cursor()
        cursor.execute("""
UPDATE wifi_scan
SET rssi = ?, bssid = ?, channel = ?, security = ?,fecha_creacion = CURRENT_TIMESTAMP
WHERE ssid = ?
""", ( rssi, bssid, channel, security,ssid))

        db.commit()
        db.close()
        return {"status": "ok"}