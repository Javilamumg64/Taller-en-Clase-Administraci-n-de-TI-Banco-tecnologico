# Troubleshooting — Pérdida de Conectividad

**Síntoma reportado:** "No tengo internet" / "No puedo acceder al sistema core" / "Caja registradora sin conexión".

---

## 🧭 Árbol de diagnóstico

```
                ┌─────────────────────────┐
                │ ¿Afecta a 1 usuario o   │
                │ a varios?               │
                └────────┬────────────────┘
                         │
        ┌────────────────┴────────────────┐
        ▼                                 ▼
   1 usuario                       Varios usuarios
        │                                 │
        ▼                                 ▼
 Capa física / DHCP            ¿Misma VLAN/sucursal?
                                          │
                       ┌──────────────────┴──────────┐
                       ▼                             ▼
                 Switch / VLAN                   Enlace WAN / ISP
```

---

## 1️⃣ Diagnóstico para 1 solo usuario

| Paso | Acción | Comando / Verificación |
|------|--------|------------------------|
| 1 | Verificar luz del puerto del switch | Inspección visual |
| 2 | Validar IP del equipo | `ipconfig` / `ip a` |
| 3 | Probar gateway | `ping <gateway>` |
| 4 | Probar DNS | `nslookup banco-tecnologico.local` |
| 5 | Revisar puerto del switch | `show interface status` |

**Solución típica:** reiniciar el puerto (`shutdown` / `no shutdown`) o renovar DHCP (`ipconfig /renew`).

---

## 2️⃣ Diagnóstico para varios usuarios de la misma VLAN

```bash
# Desde el switch de distribución:
show vlan brief
show interface trunk
show spanning-tree vlan <ID>
```

Causas frecuentes:

- VLAN no propagada en troncal.
- Bucle de spanning-tree.
- Falla del switch de acceso.

---

## 3️⃣ Diagnóstico para una sucursal completa caída

```bash
# Desde el router core:
show ip route
show ip ospf neighbor
ping <ip-router-sucursal>
traceroute <ip-router-sucursal>
```

Si el router de la sucursal no responde:

1. Verificar enlace físico con el ISP (revisar últimos eventos en SolarWinds o Zabbix).
2. Llamar al NOC del ISP con el ID de circuito (ver `wiki/Contactos-y-Escalamiento.md`).
3. En paralelo, activar enlace de respaldo 4G LTE si la sucursal lo tiene.

---

## 4️⃣ Cuando escalar

- Si tras 30 minutos el incidente no se resuelve.
- Si afecta a más de una sucursal simultáneamente (posible incidente mayor).
- Si involucra a la red de cajeros (afecta directamente al negocio).

> Ver matriz de escalamiento en `wiki/Contactos-y-Escalamiento.md`.

---

## 📚 Lecciones aprendidas

- **INC-001** demostró que el cambio de proveedor MPLS sin enlace de respaldo activo es un riesgo crítico.
- Documentar siempre los IDs de circuito de los ISPs en la wiki.
