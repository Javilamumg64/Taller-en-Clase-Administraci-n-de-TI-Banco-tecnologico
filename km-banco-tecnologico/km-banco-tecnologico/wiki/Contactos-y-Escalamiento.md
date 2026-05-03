# 📞 Contactos y Matriz de Escalamiento

---

## 🚨 Niveles de escalamiento

| Nivel | Cuándo activar | Tiempo objetivo de respuesta |
|-------|----------------|------------------------------|
| **N1** | Cualquier incidente reportado | Inmediato (mesa de servicio) |
| **N2** | Incidente que N1 no resuelve en 15 min | 15 minutos |
| **N3** | Incidente crítico o que afecta a múltiples sucursales | 30 minutos |
| **N4** | Crisis (afecta operación bancaria) | Inmediato — convocar comité |

---

## 👥 Contactos internos (ejemplo)

| Rol | Nombre | Teléfono | Correo | Horario |
|-----|--------|----------|--------|---------|
| Líder de Redes | *(asignar)* | ext. 2010 | redes-lider@... | L-V 8-17 |
| Administrador Senior | *(asignar)* | ext. 2011 | admin-sr@... | 24/7 on-call |
| Ingeniero de Seguridad | *(asignar)* | ext. 2020 | seguridad@... | L-V 8-17 |
| Gerente de TI | *(asignar)* | ext. 2001 | gerencia-ti@... | L-V 8-17 |
| Mesa de Servicio | — | ext. 1000 | mesa@... | 24/7 |

> ⚠️ Reemplazar los datos por contactos reales antes de poner en producción.

---

## 🌐 Proveedores externos

| Proveedor | Servicio | Contacto | ID Cliente |
|-----------|----------|----------|-----------|
| ISP-Principal | Enlace MPLS principal | NOC 24/7 — 1800-XXX-XXXX | BANCO-CL-001 |
| ISP-Secundario | Enlace de respaldo | NOC 24/7 — 1800-YYY-YYYY | BANCO-CL-045 |
| Proveedor 4G | Enlaces de contingencia | Soporte empresarial | BANCO-EMP-007 |

## 🆔 IDs de circuito

| Sucursal | ID circuito principal | ID respaldo |
|----------|-----------------------|-------------|
| Centro | MPLS-BANCO-CT-001 | LTE-BANCO-CT-001 |
| Zona 10 | MPLS-BANCO-Z10-002 | LTE-BANCO-Z10-002 |
| Mixco | MPLS-BANCO-MX-003 | LTE-BANCO-MX-003 |
| Villa Nueva | MPLS-BANCO-VN-004 | LTE-BANCO-VN-004 |

---

## 🧭 Diagrama de escalamiento

```
Usuario / Cliente
       │
       ▼
   Mesa de Servicio (N1)
       │
   ¿15 min sin solución?
       │
       ▼
   Equipo de Redes (N2)
       │
   ¿30 min sin solución o crítico?
       │
       ▼
   Administrador Senior + Seguridad (N3)
       │
   ¿Afecta operación bancaria?
       │
       ▼
   Gerencia TI + Comité de Crisis (N4)
```
