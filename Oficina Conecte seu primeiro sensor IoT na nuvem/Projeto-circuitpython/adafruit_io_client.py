# ============================================================
# Projeto: Franzininho IoT com Adafruit IO
# Baseado na Franzininho WiFi LAB01 - Plataforma educacional brasileira de IoT
# Autor: Fabio Souza
# LinkedIn: https://www.linkedin.com/in/engfabiosouza/
# Site: https://franzininho.com.br
# Descrição:
#   Código para conexão com Adafruit IO via MQTT
#
# Licença: Código aberto para fins educacionais e experimentais.
# ============================================================
import ssl
import adafruit_minimqtt.adafruit_minimqtt as MQTT
from adafruit_io.adafruit_io import IO_MQTT
from leds_status import io_conectado, io_desconectado
from led_rgb import set_rgb_color  
from buzzer import tocar_buzzer
from secrets import secrets
import time

# ============================================================
# CALLBACKS DE EVENTOS MQTT
# ============================================================

def conectado(client):
    """
    Chamado quando o cliente conecta ao Adafruit IO.
    """
    print("Conectado ao Adafruit IO!")
    io_conectado()

    # Assinatura dos feeds usados
    client.subscribe("sensorTemperatura")
    client.subscribe("sensorUmidade")
    client.subscribe("sensorLuminosidade")
    client.subscribe("ledRGB")
    client.subscribe("campainha")

def desconectado(client):
    """
    Chamado quando o cliente desconecta do Adafruit IO.
    """
    print("Desconectado do Adafruit IO!")
    io_desconectado()

def inscrito(client, userdata, topic, granted_qos):
    """
    Chamado quando uma inscrição em feed é confirmada.
    """
    print(f"Inscrito em {topic} com QoS {granted_qos}")

def mensagem(client, feed_id, payload):
    """
    Chamado quando uma nova mensagem é recebida de um feed inscrito.
    """
    print(f"Feed {feed_id} recebeu novo valor: {payload}")

    # Se for o feed RGB, altera a cor do LED
    if feed_id.endswith("ledRGB"):
        set_rgb_color(payload)

    # Campainha via feed
    elif feed_id.endswith("campainha"):
        # O toggle do Adafruit IO envia "ON" ou "OFF"
        if payload.upper() == "ON":
            tocar_buzzer()

# ============================================================
# FUNÇÃO PRINCIPAL DE INICIALIZAÇÃO DO IO
# ============================================================

def inicializar_io(pool):
    """
    Inicializa conexão com o Adafruit IO usando o SocketPool existente.
    """
    print("Conectando ao Adafruit IO...")

    aio_username = secrets["aio_username"]
    aio_key = secrets["aio_key"]

    # Cria cliente MQTT
    mqtt_client = MQTT.MQTT(
        broker="io.adafruit.com",
        username=aio_username,
        password=aio_key,
        socket_pool=pool,
        ssl_context=ssl.create_default_context(),
    )

    # Cria objeto IO_MQTT
    io = IO_MQTT(mqtt_client)

    # Associa callbacks
    io.on_connect = conectado
    io.on_disconnect = desconectado
    io.on_subscribe = inscrito
    io.on_message = mensagem

    # Tenta conectar
    tentativas = 0
    while tentativas < 3:
        try:
            io.connect()
            io_conectado()
            print("Conectado ao Adafruit IO com sucesso!")
            return io
        except Exception as e:
            tentativas += 1
            print(f"Erro ao conectar ao Adafruit IO (tentativa {tentativas}):", e)
            io_desconectado()
            time.sleep(5)

    raise ConnectionError("Falha ao conectar ao Adafruit IO após 3 tentativas.")
