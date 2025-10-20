# ============================================================
# Projeto: Franzininho IoT com Adafruit IO
# Baseado na Franzininho WiFi LAB01 - Plataforma educacional brasileira de IoT
# Autor: Fabio Souza
# LinkedIn: https://www.linkedin.com/in/engfabiosouza/
# Site: https://franzininho.com.br
# Descrição:
#   Código para controle do buzzer e leitura do botão.
#
# Licença: Código aberto para fins educacionais e experimentais.
# ============================================================

# buzzer.py
import time
import board
import pwmio
import digitalio

# Pinos
BUZZER_PIN = board.IO17
BUTTON_PIN = board.IO2

# Botão com pull-up
botao = digitalio.DigitalInOut(BUTTON_PIN)
botao.direction = digitalio.Direction.INPUT
botao.pull = digitalio.Pull.UP

def tocar_tom(frequencia, duracao, volume=0.5):
    """Toca um tom simples (com novo PWM por nota)"""
    # Cria PWM temporário
    buzzer = pwmio.PWMOut(BUZZER_PIN, frequency=int(frequencia), duty_cycle=int(65535 * volume))
    time.sleep(duracao)
    buzzer.deinit()  # encerra PWM para liberar o pino
    time.sleep(0.02)

def tocar_buzzer(duracao=5):
    """Toca um som de campainha 'ding-dong'"""
    print("🔔 Tocando som de campainha...")

    # "Ding"
    tocar_tom(784, 0.3)  # G5
    tocar_tom(1047, 0.4) # C6

    time.sleep(0.2)

    # "Dong"
    tocar_tom(659, 0.4)  # E5
    tocar_tom(523, 0.6)  # C5

    print("🔕 Campainha encerrada.")

def verificar_botao():
    """Retorna True se o botão for pressionado"""
    return not botao.value
