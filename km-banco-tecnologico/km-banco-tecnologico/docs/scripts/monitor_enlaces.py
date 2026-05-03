#!/usr/bin/env python3
"""
================================================================================
Script:    monitor_enlaces.py
Propósito: Monitorea la disponibilidad y latencia de los enlaces WAN del
           Banco Tecnológico hacia las sucursales y genera alertas.
Autor:     Equipo de Redes — Banco Tecnológico
Versión:   1.0
Uso:       python3 monitor_enlaces.py
================================================================================
"""

import subprocess
import datetime
import smtplib
from email.mime.text import MIMEText

# --- Configuración ---
ENLACES = {
    "Sucursal-Centro":      "10.20.1.1",
    "Sucursal-Zona10":      "10.20.2.1",
    "Sucursal-Mixco":       "10.20.3.1",
    "Sucursal-Villa-Nueva": "10.20.4.1",
    "Datacenter-DR":        "10.30.0.1",
}

UMBRAL_LATENCIA_MS = 80          # ms — más allá de esto se reporta
UMBRAL_PERDIDA_PCT = 5           # % de paquetes perdidos
DESTINATARIO_ALERTA = "redes@banco-tecnologico.local"
LOG_PATH = "/var/log/monitor_enlaces.log"


def hacer_ping(host: str, conteo: int = 5) -> dict:
    """Ejecuta ping y devuelve estadísticas básicas."""
    try:
        salida = subprocess.run(
            ["ping", "-c", str(conteo), "-W", "2", host],
            capture_output=True, text=True, timeout=20
        )
        texto = salida.stdout
        # Parseo simple de la salida de ping
        perdida = 100
        latencia = None
        for linea in texto.splitlines():
            if "packet loss" in linea:
                perdida = int(linea.split("%")[0].split()[-1])
            if "rtt" in linea or "round-trip" in linea:
                # ej: rtt min/avg/max/mdev = 1.2/3.4/5.6/0.7 ms
                partes = linea.split("=")[1].strip().split("/")
                latencia = float(partes[1])
        return {"perdida": perdida, "latencia": latencia}
    except Exception as e:
        return {"perdida": 100, "latencia": None, "error": str(e)}


def registrar(mensaje: str) -> None:
    ts = datetime.datetime.now().isoformat(timespec="seconds")
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] {mensaje}\n")
    print(f"[{ts}] {mensaje}")


def enviar_alerta(asunto: str, cuerpo: str) -> None:
    msg = MIMEText(cuerpo)
    msg["Subject"] = asunto
    msg["From"] = "monitor@banco-tecnologico.local"
    msg["To"] = DESTINATARIO_ALERTA
    try:
        with smtplib.SMTP("smtp-interno.banco-tecnologico.local") as s:
            s.send_message(msg)
        registrar(f"Alerta enviada: {asunto}")
    except Exception as e:
        registrar(f"ERROR al enviar alerta: {e}")


def main() -> None:
    registrar("===== Inicio de monitoreo =====")
    incidencias = []

    for nombre, ip in ENLACES.items():
        r = hacer_ping(ip)
        if r["perdida"] >= UMBRAL_PERDIDA_PCT:
            msg = f"{nombre} ({ip}): pérdida {r['perdida']}%"
            incidencias.append(msg)
            registrar(f"ALERTA — {msg}")
        elif r["latencia"] and r["latencia"] > UMBRAL_LATENCIA_MS:
            msg = f"{nombre} ({ip}): latencia {r['latencia']} ms"
            incidencias.append(msg)
            registrar(f"ADVERTENCIA — {msg}")
        else:
            registrar(f"OK — {nombre} ({ip}): {r['latencia']} ms")

    if incidencias:
        enviar_alerta(
            asunto="[MONITOR-RED] Incidencias detectadas en enlaces WAN",
            cuerpo="\n".join(incidencias),
        )

    registrar("===== Fin de monitoreo =====")


if __name__ == "__main__":
    main()
