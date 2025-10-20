# ============================================================
# Projeto: Franzininho IoT com Adafruit IO
# Baseado na Franzininho WiFi LAB01 - Plataforma educacional brasileira de IoT
# Autor: Fabio Souza
# LinkedIn: https://www.linkedin.com/in/engfabiosouza/
# Site: https://franzininho.com.br
# Descrição:
#   Código para conexão WiFi usando credenciais do secrets.py.
#
# Licença: Código aberto para fins educacionais e experimentais.
# ============================================================


import wifi
import socketpool
import time
import microcontroller
from secrets import secrets
from leds_status import wifi_conectando, wifi_conectado, wifi_desconectado

def conectar_wifi(timeout=20, tentativas=3):
    """
    Conecta ao WiFi usando credenciais do secrets.py.
    Retorna o objeto socketpool.
    """
    ssid = secrets["ssid"]
    password = secrets["password"]

    for tentativa in range(1, tentativas + 1):
        print(f"Tentando conectar ao WiFi ({tentativa}/{tentativas})...")
        wifi_desconectado()
        start_time = time.monotonic()

        while (time.monotonic() - start_time) < timeout:
            try:
                wifi_conectando()
                wifi.radio.connect(ssid, password)
                print(f"Conectado ao WiFi: {ssid}")
                print("Endereço IP:", wifi.radio.ipv4_address)
                wifi_conectado()
                pool = socketpool.SocketPool(wifi.radio)
                return pool
            except Exception as e:
                print("Falha ao conectar WiFi:", e)
                time.sleep(2)
                wifi_conectando()  # pisca enquanto tenta

        print("Timeout ao tentar conectar. Tentando novamente...")
        time.sleep(3)

    print("Não foi possível conectar ao WiFi após várias tentativas.")
    wifi_desconectado()
    time.sleep(5)
    microcontroller.reset()
