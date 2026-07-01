from flask import render_template, url_for, request,  redirect, session
import sqlite3

def movementScanRouter(app):
    @app.route('/MovementScan',methods=['POST'])
    def movementSacan():
        conn = sqlite3.connect("Eye.db")
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS registros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha TEXT DEFAULT (DATE('now', 'localtime')),
    hora TEXT DEFAULT (TIME('now', 'localtime')))
""")
        cursor.execute("INSERT INTO registros DEFAULT VALUES")
        conn.commit()
        conn.close()

        return {"status":"ok"}
    