# INC-002 — Saturación del Firewall Perimetral

| Campo                | Valor |
|----------------------|-------|
| **ID Incidente**     | INC-002 |
| **Fecha/Hora inicio**| 2026-04-28 14:02 |
| **Fecha/Hora cierre**| 2026-04-28 15:10 |
| **Duración total**   | 1 h 08 min |
| **Severidad**        | Alta 🟠 |
| **Servicios afectados** | Banca en línea, app móvil, correo externo |
| **Reportado por**    | Mesa de servicio (múltiples reportes de clientes) |
| **Asignado a**       | Equipo de Redes + Equipo de Seguridad |

---

## 1. Descripción

A las 14:02 los usuarios externos comenzaron a reportar lentitud extrema y errores intermitentes al acceder a la banca en línea. El monitoreo del firewall perimetral mostró el CPU al **98%** y la cola de conexiones cercana al límite.

## 2. Diagnóstico

Siguiendo `troubleshooting/latencia-alta.md`:

1. Validación inicial: `ping` a la IP pública con latencia > 400 ms.
2. Acceso al firewall: dashboard mostraba **45,000 conexiones concurrentes** (capacidad nominal: 50,000).
3. Análisis de logs: gran volumen de tráfico SYN proveniente de un rango de IPs en el extranjero.
4. Conclusión preliminar: **ataque de denegación de servicio (DDoS) de baja intensidad**.

## 3. Causa raíz

Ataque tipo SYN flood dirigido al portal de banca en línea, originado desde una botnet distribuida.

## 4. Solución aplicada

1. Activación de regla de mitigación DDoS en el firewall:

```
ip access-list extended ANTI-DDOS
 deny tcp any host 200.x.x.10 eq 443 syn rate-limit
 permit ip any any
```

2. Coordinación con el ISP para activar **scrubbing** de tráfico aguas arriba.
3. Bloqueo geográfico temporal (geo-IP) de los rangos de origen del ataque.
4. Notificación al CISO y al área de comunicación.

## 5. Lecciones aprendidas

- ⚠️ El firewall no contaba con reglas anti-DDoS pre-configuradas listas para activarse.
- ⚠️ El procedimiento de coordinación con el ISP para scrubbing no estaba documentado.
- ✅ El equipo de turno aplicó correctamente el árbol de diagnóstico de la base de conocimiento.

## 6. Acciones de seguimiento

| Acción | Responsable | Estado |
|--------|-------------|--------|
| Crear plantilla de reglas anti-DDoS pre-configuradas | Equipo Seguridad | En proceso |
| Documentar contacto y procedimiento de scrubbing del ISP | Documentador 2 | ✅ Completado |
| Evaluar contratación de servicio anti-DDoS dedicado | Gerencia TI | Pendiente |

## 7. Métrica

> Gracias a que la guía `latencia-alta.md` ya estaba documentada en la base de conocimiento, **dos miembros junior del equipo pudieron iniciar el diagnóstico sin esperar al administrador senior**, lo que redujo el tiempo de respuesta inicial de unos 30 minutos estimados a 8 minutos reales. ✅
