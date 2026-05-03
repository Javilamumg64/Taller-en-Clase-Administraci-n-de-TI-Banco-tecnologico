# INC-001 — Caída del enlace MPLS principal

| Campo                | Valor |
|----------------------|-------|
| **ID Incidente**     | INC-001 |
| **Fecha/Hora inicio**| 2026-04-15 09:14 |
| **Fecha/Hora cierre**| 2026-04-15 10:42 |
| **Duración total**   | 1 h 28 min |
| **Severidad**        | Crítica 🔴 |
| **Servicios afectados** | Sucursal Mixco — toda la operación |
| **Reportado por**    | Operador de cajas, Sucursal Mixco |
| **Asignado a**       | Equipo de Redes — turno mañana |

---

## 1. Descripción del incidente

A las 09:14 los cajeros y el sistema core de la sucursal Mixco perdieron conectividad con el data center principal. El monitoreo (Zabbix) levantó alerta de pérdida de paquetes al 100% hacia `10.20.3.1`.

## 2. Diagnóstico realizado

Siguiendo la guía `troubleshooting/perdida-conectividad.md`:

1. ✅ Se descartó problema local en estaciones (varios usuarios afectados).
2. ✅ Se descartó VLAN local (toda la sucursal afectada).
3. ✅ Desde el router core: `ping 10.20.3.1` → 100% de pérdida.
4. ✅ `show ip ospf neighbor` mostró al vecino MPLS en estado DOWN.
5. ✅ Se contactó al NOC del ISP con el ID de circuito **MPLS-BANCO-MX-003**.

## 3. Causa raíz

El ISP confirmó **corte de fibra** en el último tramo, ocasionado por trabajos de construcción municipal no notificados.

## 4. Solución aplicada

1. Activación del enlace de contingencia 4G LTE (router secundario `Cradlepoint-MX`).
2. Redistribución temporal de rutas vía OSPF con métrica más alta:

```
router ospf 100
 redistribute static metric 200 subnets
```

3. Una vez el ISP restableció el servicio (10:30), se validó el regreso del vecino OSPF y se desactivó el enlace de respaldo a las 10:42.

## 5. Evidencias

- Captura de Zabbix con la ventana de pérdida.
- Reporte del NOC del ISP (Ticket ISP #884512).
- Logs del router core (archivados en `/var/log/red/INC-001/`).

## 6. Lecciones aprendidas

- ✅ El enlace de respaldo 4G **funcionó correctamente**, validando la inversión.
- ⚠️ El tiempo de detección fue mayor al esperado (4 minutos): se ajustaron umbrales en Zabbix.
- ⚠️ No todo el equipo conocía el procedimiento de activación del 4G. **Acción**: capacitación cruzada agendada para la siguiente semana.

## 7. Acciones de seguimiento

| Acción | Responsable | Fecha |
|--------|-------------|-------|
| Capacitación cruzada sobre enlace de contingencia | Líder de redes | 2026-04-22 |
| Documentar IDs de circuito de todos los ISPs en wiki | Documentador 1 | 2026-04-20 |
| Reducir umbral de alerta a 60 seg | Equipo de monitoreo | 2026-04-18 |
