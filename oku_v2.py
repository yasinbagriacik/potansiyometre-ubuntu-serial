import serial
import csv
from datetime import datetime

# CSV dosyasına yazma modu ('a' = append, varsa ekle, yoksa oluştur)
with open('veri.csv', 'a', newline='') as f:
    writer = csv.writer(f)
    
    # Başlık satırı (dosya boşsa ekle)
    import os
    if os.stat('veri.csv').st_size == 0:
        writer.writerow(['Zaman', 'Deger', 'Voltaj'])
    
    # Seri port bağlantısı
    ser = serial.Serial('/dev/ttyUSB0', 9600)
    print("Veri okunuyor... Durdurmak icin Ctrl+C")
    
    while True:
        line = ser.readline().decode('utf-8').strip()
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Parse: "Deger: 515 | Voltaj: 2.52"
        try:
            parts = line.split('|')
            deger = parts[0].split(':')[1].strip()
            voltaj = parts[1].split(':')[1].strip()
            
            writer.writerow([now, deger, voltaj])
            print(f"{now} | Deger: {deger} | Voltaj: {voltaj}")
        except:
            print(f"Hatali veri: {line}")
