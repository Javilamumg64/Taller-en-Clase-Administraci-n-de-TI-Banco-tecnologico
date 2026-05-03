# Procedimiento 02 — Respaldo de Configuraciones de Red

**Versión:** 1.0  
**Periodicidad:** Diaria (automatizado) y manual antes de cada cambio.  
**Criticidad:** ALTA 🔴

---

## 1. Propósito

Garantizar que todas las configuraciones de equipos de red (routers, switches, firewalls) cuenten con respaldos actualizados que permitan una recuperación rápida ante fallos o cambios no planificados.

## 2. Alcance

- Routers core y de borde.
- Switches de distribución y acceso.
- Firewalls perimetrales.
- Controladoras WiFi.

## 3. Procedimiento

### 3.1 Respaldo automático (diario)

El servidor de gestión `mgmt-srv-01` ejecuta diariamente a las 02:00 el script `backup_configs.sh` que:

1. Se conecta vía SSH a cada equipo del inventario.
2. Ejecuta `show running-config`.
3. Almacena la salida con nombre `<hostname>_<fecha>.cfg` en el repositorio Git interno.
4. Notifica por correo al equipo de redes el resultado.

### 3.2 Respaldo manual antes de un cambio

```bash
ssh netadmin@<ip-equipo>
terminal length 0
show running-config
```

Copiar la salida y guardarla en `backups/manuales/<equipo>_<fecha>_pre-cambio.cfg`.

### 3.3 Restauración

```
configure terminal
copy tftp://10.0.0.50/<archivo>.cfg running-config
```

> ⚠️ Validar siempre la versión del IOS y el modelo del equipo antes de restaurar.

## 4. Política de retención

| Tipo de respaldo | Retención |
|------------------|-----------|
| Diario           | 30 días   |
| Semanal          | 6 meses   |
| Mensual          | 2 años    |

## 5. Verificación

Cada lunes el responsable de turno valida que existan respaldos del día anterior para todos los equipos en el inventario.
