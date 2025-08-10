import serial
import time

# Cambia esto si tu adaptador aparece como otro puerto
SERIAL_PORT = '/dev/ttyUSB0'
BAUDRATE = 1250  # Cambia esto si tu equipo usa otro baudrate

# Abre el puerto serial

# Abre el archivo de log en modo append
log_file = open("sniffer.log", "a")

ser = serial.Serial(SERIAL_PORT, BAUDRATE, timeout=1)
print(f"Escuchando en {SERIAL_PORT} a {BAUDRATE} baudios...")

try:
    while True:
        data = ser.read(64)  # Lee hasta 64 bytes, ajusta según el frame de tu equipo
        if data:
            hex_data = data.hex()
            print(hex_data, data)
            # Escribe en el archivo de log
            log_file.write(f"{hex_data} {data}\n")
            log_file.flush()
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nFinalizado por el usuario.")
finally:
    ser.close()
    log_file.close()
