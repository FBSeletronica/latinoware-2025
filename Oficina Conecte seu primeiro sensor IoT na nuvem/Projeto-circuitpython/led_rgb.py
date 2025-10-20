# led_rgb.py
# ============================================================
# Projeto: Franzininho IoT com Adafruit IO
# Baseado na Franzininho WiFi LAB01 - Plataforma educacional brasileira de IoT
# Autor: Fabio Souza
# LinkedIn: https://www.linkedin.com/in/engfabiosouza/
# Site: https://franzininho.com.br
# Descrição:
#   Código para controle de LED RGB 
#
# Licença: Código aberto para fins educacionais e experimentais.
# ============================================================

import board
import pwmio

# Configura os canais RGB como saídas PWM
led_r = pwmio.PWMOut(board.IO14, frequency=1000, duty_cycle=0)
led_g = pwmio.PWMOut(board.IO13, frequency=1000, duty_cycle=0)
led_b = pwmio.PWMOut(board.IO12, frequency=1000, duty_cycle=0)

def _hex_to_rgb(hex_color):
    """Converte uma string hexadecimal (#RRGGBB) para tupla (r, g, b) de 0-255"""
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def set_rgb_color(hex_color):
    """
    Define a cor do LED RGB.
    hex_color: string no formato '#RRGGBB'
    """
    try:
        r, g, b = _hex_to_rgb(hex_color)
        # PWM usa valores 0–65535, converter de 0–255
        led_r.duty_cycle = int((r / 255) * 65535)
        led_g.duty_cycle = int((g / 255) * 65535)
        led_b.duty_cycle = int((b / 255) * 65535)
        print(f"LED RGB -> R:{r} G:{g} B:{b}")
    except Exception as e:
        print("Erro ao definir cor RGB:", e)

set_rgb_color("#000000")