import serial

# Adapter le port selon ton système (Windows = COMx, Linux = /dev/ttyACM0)
ser = serial.Serial("/dev/ttyACM0", 9600, timeout=1)

def lire_donnee():
    ligne = ser.readline().decode("utf-8").strip()
    return ligne if ligne else None
