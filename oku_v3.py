import serial
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
from datetime import datetime

# InfluxDB ayarları
INFLUXDB_URL = "http://localhost:8086"
INFLUXDB_TOKEN = "D2AV5bdI6cyatKJ1qnbp33TBUJZ8KaJN9kvh6jGndZFphoQNn5pHK64LEdJHFbUnz4QWtLfmwzEWiUD8K7xJgQ=="
INFLUXDB_ORG = "myorg"
INFLUXDB_BUCKET = "potansiyometre"

# InfluxDB bağlantısı
client = InfluxDBClient(url=INFLUXDB_URL, token=INFLUXDB_TOKEN, org=INFLUXDB_ORG)
write_api = client.write_api(write_options=SYNCHRONOUS)
print("✅ InfluxDB'ye baglanildi")

# Seri port bağlantısı
ser = serial.Serial('/dev/ttyUSB0', 9600)
print("✅ Arduino'ya baglanildi")
print("Veri akisi basladi... (Durdurmak icin Ctrl+C)")

try:
    while True:
        line = ser.readline().decode('utf-8').strip()
        
        # Parse: "Deger: 515 | Voltaj: 2.52"
        try:
            parts = line.split('|')
            deger = float(parts[0].split(':')[1].strip())
            voltaj = float(parts[1].split(':')[1].strip())
            
            # InfluxDB'ye yaz
            point = Point("potansiyometre") \
                .tag("kaynak", "arduino") \
                .field("deger", deger) \
                .field("voltaj", voltaj) \
                .time(datetime.utcnow())
            
            write_api.write(bucket=INFLUXDB_BUCKET, org=INFLUXDB_ORG, record=point)
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Deger: {deger} | Voltaj: {voltaj}")
            
        except Exception as e:
            print(f"Hatali veri: {line} | Hata: {e}")

except KeyboardInterrupt:
    print("\nDurduruluyor...")

finally:
    ser.close()
    client.close()
    print("Baglantilar kapatildi.")
