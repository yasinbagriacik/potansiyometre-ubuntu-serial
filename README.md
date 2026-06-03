# Potansiyometre Ubuntu Serial

Arduino Uno + potansiyometre ile Ubuntu Linux'ta Python ile seri port verisi okuma, InfluxDB'ye kaydetme ve Grafana dashboard ile canlı izleme projesi.

## Donanım
- Arduino Uno
- 10kΩ Potansiyometre
- Jumper kablolar

## Bağlantı
- Potansiyometre orta bacağı → Arduino A0
- Sol bacak → 5V
- Sağ bacak → GND

## Yazılım
- Arduino IDE 2.3.9 (Ubuntu, --no-sandbox ile çalıştırıldı)
- Python 3 + pyserial + influxdb-client
- Ubuntu 26.04 sanal makine
- InfluxDB 2.7 (Docker)
- Grafana (Docker)

## Dosyalar
- `oku.py` - Basit seri port okuma
- `oku_v2.py` - CSV'ye kaydetme + zaman damgası
- `oku_v3.py` - InfluxDB'ye canlı yazma
- `veri.csv` - Örnek veri kaydı
- `dashboard.png` - Grafana dashboard ekran görüntüsü

## Mimarisi

[Sensör] → [Arduino] → [Seri Port] → [Python] → [InfluxDB] → [Grafana]


## Dashboard
![Grafana Dashboard](dashboard.png)

## Gelecek
- [x] InfluxDB entegrasyonu
- [x] Grafana dashboard
- [ ] Endüstriyel sensörler (DHT22, ACS712)
- [ ] Modbus TCP ile PLC haberleşme
- [ ] MQTT entegrasyonu

## Hakkında
Kontrol ve Otomasyon Teknikerliği öğrencisi tarafından, endüstriyel IoT ve sistem altyapısı öğrenimi kapsamında geliştirilmiştir.
