# ============================================================
# Projeto: Franzininho IoT com Adafruit IO
# Baseado na Franzininho WiFi LAB01 - Plataforma educacional brasileira de IoT
# Autor: Fabio Souza
# LinkedIn: https://www.linkedin.com/in/engfabiosouza/
# Site: https://franzininho.com.br
# Descrição:
#   Código para leitura dos sensores ambientais (DHT11 ou interno), 
#   e do LDR de luminosidade.
#
# Licença: Código aberto para fins educacionais e experimentais.
# ============================================================


import board
import analogio

# tipo_sensor = "SENSOR_INTERNO"
tipo_sensor = "SENSOR_DHT"

# --- Configuração do LDR ---
ldr = analogio.AnalogIn(board.IO1)

def ler_luminosidade():
    """Lê o valor analógico do LDR (0-65535) e converte em porcentagem."""
    valor = ldr.value
    luminosidade = (1 - (valor / 65535)) * 100  # % de luz (0=escuro, 100=claro)
    return round(luminosidade, 2)


# --- Configuração de sensores de temperatura/umidade ---
if tipo_sensor == "SENSOR_INTERNO":
    import microcontroller
    import random

    def ler_sensor_ambiental():
        temperature = microcontroller.cpu.temperature
        humidity = random.randint(50, 100)
        return temperature, humidity

else:
    import adafruit_dht
    dht = adafruit_dht.DHT11(board.IO15)

    def ler_sensor_ambiental():
        try:
            temperature = dht.temperature
            humidity = dht.humidity
            return temperature, humidity
        except RuntimeError as e:
            print("Falha na Leitura do DHT:", e.args)
            return None, None
