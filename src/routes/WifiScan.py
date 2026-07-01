from flask import render_template, url_for, request,  redirect, session
import sqlite3

def WifiScan(app):
    
    @app.route('/WifiScan',methods=['POST'])
    
    
    def GetWifis():
        """
        This is responsible for obtaining Wi-Fi networks; I usually run it at startup.
        """
        db = sqlite3.connect("Eye.db")
        ssid = request.form['ssid']
        rssi = request.form['rssi']
        bssid = request.form['bssid']
        channel = request.form['channel']
        security = request.form['security']
        cursor = db.cursor()
        exist = cursor.execute("SELECT bssid FROM wifi_scan WHERE bssid = ?",(bssid,))
        redes = exist.fetchone()
        if redes != None:
            for bsid in redes:
                if bsid == bssid:
                    cursor.execute("""
                        UPDATE wifi_scan
                        SET rssi = ?, channel = ?, security = ?,fecha_creacion = CURRENT_TIMESTAMP
                        WHERE bssid = ?
                        """, ( rssi, channel, security,bssid))
                    db.commit()
                    db.close()
                    return {"message":"Wi-Fi network updated"},204
                else:    
                    cursor.execute("""
                    INSERT INTO wifi_scan (ssid, rssi, bssid, channel, security)
                    VALUES (?, ?, ?, ?, ?)
                    """, (ssid, rssi, bssid, channel, security))
                    db.commit()
                    db.close()
                    return {"message":"Wi-Fi network created"},201
        else:
            return {"message":"resource not found"},404
        
    @app.route('/WifiUpdate',methods=['POST'])
    def updateWifis():
        """
        This is responsible for updating Wi-Fi networks
        """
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
        return {"message":"Wi-Fi network updated"},204