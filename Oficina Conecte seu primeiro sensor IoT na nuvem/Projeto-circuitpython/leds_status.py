# ============================================================
# Projeto: Franzininho IoT com Adafruit IO
# Baseado na Franzininho WiFi LAB01 - Plataforma educacional brasileira de IoT
# Autor: Fabio Souza
# LinkedIn: https://www.linkedin.com/in/engfabiosouza/
# Site: https://franzininho.com.br
# Descrição:
#   Código para controle dos leds de status do sistema.
#
# Licença: Código aberto para fins educacionais e experimentais.
# ============================================================


import board
import digitalio

# Define pinos dos LEDs
LED_WIFI = digitalio.DigitalInOut(board.IO21)  # LED Azul
LED_WIFI.direction = digitalio.Direction.OUTPUT

LED_IO = digitalio.DigitalInOut(board.IO33)    # LED Amarelo
LED_IO.direction = digitalio.Direction.OUTPUT


def wifi_conectando():
    """Pisca o LED Azul enquanto tenta conectar."""
    LED_WIFI.value = not LED_WIFI.value


def wifi_conectado():
    """Acende LED Azul fixo quando conectado."""
    LED_WIFI.value = True


def wifi_desconectado():
    """Apaga LED Azul quando desconectado."""
    LED_WIFI.value = False


def io_conectado():
    """Acende LED Amarelo fixo quando conectado ao Adafruit IO."""
    LED_IO.value = True


def io_desconectado():
    """Apaga LED Amarelo quando desconectado do Adafruit IO."""
    LED_IO.value = False
