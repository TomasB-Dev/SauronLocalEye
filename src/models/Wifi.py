import math
class Wifi():
    def __init__(self,id,ssid,rssi,bssid,channel, security,fecha_creacion):
        self.id = id
        self.ssid = ssid
        self.rssi = rssi
        self.bssid = bssid
        self.channel = channel
        self.security = security
        self.fecha_creacion = fecha_creacion
        


    def calculate_distance(self):
        REFERENCE_SIGNAL = -22
        # es por 35 porque en interior se calcula x3 si fuera campo descubierto x2, dios sabe porque pero es asi , mas calibracion por paredes aprox
        total_distance =  10 ** ((REFERENCE_SIGNAL - int(self.rssi)) / 39)

        return total_distance
    
    def to_dict(self):
        return {
            "id": self.id,
            "ssid": self.ssid,
            "rssi": self.rssi,
            "bssid": self.bssid,
            "channel": self.channel,
            "security": self.security,
            "fecha_creacion": self.fecha_creacion,
            "distance": self.calculate_distance()
        }