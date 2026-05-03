# Troubleshooting — Latencia Alta en la Red

**Síntoma reportado:** "El sistema está lento", "Las transacciones tardan", "El correo no carga".

---

## 1. Definición operativa

Se considera **latencia alta** cuando:

- En LAN: ping promedio > 10 ms entre cliente y servidor interno.
- En WAN: ping promedio > 80 ms entre sucursal y data center principal.
- En aplicaciones críticas (core bancario): respuesta > 2 segundos.

## 2. Mediciones iniciales

```bash
# Desde el equipo afectado:
ping -n 20 10.10.40.10           # Windows
ping -c 20 10.10.40.10           # Linux
tracert 10.10.40.10              # ruta y latencia por salto
mtr 10.10.40.10                  # mejor que traceroute (Linux)
```

## 3. Causas comunes y diagnóstico

| Causa probable | Cómo verificar | Solución típica |
|----------------|----------------|-----------------|
| Saturación de enlace WAN | Gráficas de utilización en Zabbix | Identificar tráfico anómalo / aumentar QoS |
| Bucle de capa 2 | `show spanning-tree` con muchos cambios | Aislar puerto problemático |
| Servidor saturado | `top`/`htop` en el servidor destino | Escalar a equipo de servidores |
| DNS lento | `nslookup` con tiempo > 500 ms | Cambiar a DNS secundario |
| Microcortes ISP | `mtr` con pérdida intermitente en un salto | Reportar al ISP |

## 4. Captura de evidencia

Antes de aplicar correctivos, **siempre** capturar evidencia:

```bash
# Captura de tráfico (10 segundos en un puerto del switch)
tcpdump -i eth0 -w /tmp/captura.pcap -G 10 -W 1
```

## 5. Buenas prácticas

- Mantener QoS activado para tráfico del core bancario (DSCP EF).
- Revisar periódicamente los topes de utilización (alertar al 70%).
- Documentar cualquier hallazgo nuevo en `docs/incidentes/`.
