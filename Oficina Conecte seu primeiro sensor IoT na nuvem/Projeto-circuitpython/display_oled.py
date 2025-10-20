# ============================================================
# Projeto: Franzininho IoT com Adafruit IO
# Baseado na Franzininho WiFi LAB01 - Plataforma educacional brasileira de IoT
# Autor: Fabio Souza
# LinkedIn: https://www.linkedin.com/in/engfabiosouza/
# Site: https://franzininho.com.br
# Descrição:
#   Código para exibição de informações em display OLED 128x64 via I2C
#
# Licença: Código aberto para fins educacionais e experimentais.
# ============================================================

import board
import busio
import adafruit_ssd1306

# Inicializa o barramento I2C
i2c = busio.I2C(scl=board.IO9, sda=board.IO8)

# Inicializa o display OLED 128x64
oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c)

def mostrar_texto(linhas):
    """
    Exibe até 6 linhas de texto no OLED.
    Parâmetro: linhas (lista de strings)
    """
    oled.fill(0)  # limpa a tela
    for i, texto in enumerate(linhas[:6]):  # máximo de 6 linhas
        oled.text(texto, 0, i * 10, 1)
    oled.show()


def mostrar_sensores(temp, umi, lum, wifi_ok=True, io_ok=True):
    """
    Exibe os valores dos sensores e status no OLED.
    """
    oled.fill(0)
    oled.text("Franzininho IoT", 0, 0, 1)
    oled.text(f"Temp: {temp:.1f} C", 0, 15, 1)
    oled.text(f"Umid: {umi:.1f} %", 0, 25, 1)
    oled.text(f"Lum:  {lum:.1f} %", 0, 35, 1)

    # Indicadores de status
    status_wifi = "WiFi: OK" if wifi_ok else "WiFi: --"
    status_io = "IO: OK" if io_ok else "IO: --"
    oled.text(status_wifi, 0, 50, 1)
    oled.text(status_io, 70, 50, 1)

    oled.show()