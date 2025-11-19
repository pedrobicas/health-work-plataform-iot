import network
import time
from machine import Pin, SoftI2C, ADC
import dht
import ujson
from umqtt.simple import MQTTClient
import mpu6050

# MQTT
MQTT_CLIENT_ID = "esp32-saude-01-v2"
MQTT_BROKER    = "demo.thingsboard.io"
MQTT_USER      = "3NuKDCSQOeTWc36oDiMy"
MQTT_PASSWORD  = ""
MQTT_TOPIC     = "v1/devices/me/telemetry"

# Inicialização dos Sensores
sensor_dht = dht.DHT22(Pin(15))
sensor_ldr = ADC(Pin(34))
sensor_ldr.atten(ADC.ATTN_11DB)
i2c = SoftI2C(scl=Pin(22), sda=Pin(21))
sensor_mpu = mpu6050.accel(i2c)

print("Sensores inicializados.")

# Conexão WiFi
print("Conectando ao WiFi", end="")
sta_if = network.WLAN(network.STA_IF)
sta_if.active(True)
sta_if.connect('Wokwi-GUEST', '')
while not sta_if.isconnected():
    print(".", end="")
    time.sleep(0.1)
print(" Conectado!")

# Conexão MQTT
print("Conectando ao ThingsBoard (Device)... ", end="")
try:
    client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER, user=MQTT_USER, password=MQTT_PASSWORD)
    client.connect()
    print("Conectado!")
except OSError as e:
    print(f"Falha ao conectar ao MQTT: {e}")

prev_message = ""

# Funções de Leitura
def ler_postura(accel_data):
    acel_y = accel_data.get('AcY', 0)
    if abs(acel_y) > 9000:
        return "inclinada"
    elif abs(acel_y) > 4000:
        return "neutra"
    else:
        return "boa"

def ler_luminosidade_pc(raw_value):
    luminosidade = ( (4095 - raw_value) / 4095 ) * 100
    return round(luminosidade, 2)

# Loop Principal
while True:
    try:
        print("Medindo condições... ", end="")
        
        # 1 Leitura do DHT22
        sensor_dht.measure()
        temp = sensor_dht.temperature()
        hum = sensor_dht.humidity()
        
        # 2 Leitura do LDR
        ldr_raw = sensor_ldr.read()
        luminosidade_pc = ler_luminosidade_pc(ldr_raw)
        
        # 3 Leitura do MPU6050
        accel_data = sensor_mpu.get_values()
        postura_status = ler_postura(accel_data)
        
        # JSON para o ThingsBoard
        message_data = {
            "temperatura": temp,
            "umidade": hum,
            "luminosidade": luminosidade_pc,
            "postura": postura_status
        }
        
        message = ujson.dumps(message_data)
        
        if message != prev_message:
            print("Mudança detectada!")
            print(f"Enviando para ThingsBoard: {message}")
            client.publish(MQTT_TOPIC, message)
            prev_message = message
        else:
            print("Sem mudança.")
            
        time.sleep(2)

    except Exception as e:
        print(f"Erro no loop: {e}")
        time.sleep(5)