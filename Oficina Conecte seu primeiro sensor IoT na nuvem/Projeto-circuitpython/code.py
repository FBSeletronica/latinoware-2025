# ============================================================
# Projeto: Franzininho IoT com Adafruit IO
# Baseado na Franzininho WiFi LAB01 - Plataforma educacional brasileira de IoT
# Autor: Fabio Souza
# LinkedIn: https://www.linkedin.com/in/engfabiosouza/
# Site: https://franzininho.com.br
# Descrição:
#   Código principal para leitura de sensores ambientais,
#   controle de LED RGB via Adafruit IO, exibição em display OLED
#   e buzzer com botão.
#
# Licença: Código aberto para fins educacionais e experimentais.
# ============================================================
import time
from wifi_connect import conectar_wifi
from adafruit_io_client import inicializar_io
from sensor import lﾭ�ensor_ambiental, ler_luminosidade
from leds_status import wifi_desconectado, io_desconectado
from display_oled import mostrar_sensores, mostrar_texto
from buzzer import verificar_botao, tocar_buzzer

# Mensagem inicial
mostrar_texto([
    "Iniciando...",
    "Conectando WiFi",
])

# Conexão WiFi e IO
radio = conectar_wifi()
mostrar_texto(["WiFi OK", "Conectando Adafruit IO..."])
io = inicializar_io(radio)
mostrar_texto(["Conectado ao IO", "Iniciando leitura..."])

last = 0
wifi_ok = True
io_ok = True

while True:
    try:
        io.loop()  # mantém o cliente ativo

        # Verifica botão para tocar buzzer
        if verificar_botao():
            print("Botão pressionado! Tocando buzzer...")
            tocar_buzzer()

        if (time.monotonic() - last) >= 30:
            # --- Leitura dos sensores ---
            temperature, humidity = ler_sensor_ambiental()
            luminosidade = ler_luminosidade()

            if temperature is not None and humidity is not None:
                print(f"Temperatura: {temperature} °C")
                print(f"Umidade: {humidity} %")
                io.publish("sensorTemperatura", temperature)
                io.publish("sensorUmidade", humidity)

            print(f"Luminosidade: {luminosidade} %")
            io.publish("sensorLuminosidade", luminosidade)

            # --- Atualiza display ---
            mostrar_sensores(
                temperature if temperature else 0,
                humidity if humidity else 0,
                luminosidade,
                wifi_ok,
                io_ok
            )

            last = time.monotonic()

    except (ConnectionError, RuntimeError) as e:
        print("Erro de conexão MQTT:", e)
        io_desconectado()
        io_ok = False
        mostrar_texto(["Reconectando...", "MQTT..."])
        try:
            io.reconnect()
            io_ok = True
        except Exception:
            print("Reconexão falhou, reiniciando WiFi...")
            wifi_desconectado()
            wifi_ok = False
            mostrar_texto(["Reconectando...", "WiFi..."])
            radio = conectar_wifi()
            wifi_ok = True
            io = inicializar_io(radio)
            io_ok = True
    except Exception as e:
        print("Erro inesperado:", e)
        mostrar_texto(["Erro!", str(e)])
        time.sleep(5)
