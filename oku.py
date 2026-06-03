import serial

ser = serial.Serial('/dev/ttyUSB0', 9600)
while True:
    line = ser.readline().decode('utf-8').strip()
    print(line)
