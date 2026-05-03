# Procedimiento 03 — Gestión de VLANs

**Versión:** 1.0  
**Criticidad:** MEDIA 🟡

---

## 1. Propósito

Estandarizar la creación, modificación y eliminación de VLANs en la infraestructura del Banco Tecnológico.

## 2. Inventario de VLANs

| VLAN ID | Nombre        | Propósito                       | Subred           |
|---------|---------------|---------------------------------|------------------|
| 10      | ADMIN         | Administración de equipos       | 10.10.10.0/24    |
| 20      | USUARIOS      | Estaciones de trabajo del personal | 10.10.20.0/24 |
| 30      | CAJEROS       | Red de cajeros automáticos      | 10.10.30.0/24    |
| 40      | SERVIDORES    | Granja de servidores internos   | 10.10.40.0/24    |
| 50      | INVITADOS     | WiFi para visitantes            | 192.168.50.0/24  |
| 99      | NATIVA        | VLAN nativa de troncales        | —                |

## 3. Procedimiento de creación de una nueva VLAN

```
configure terminal
vlan <ID>
 name <NOMBRE_VLAN>
 exit
interface vlan <ID>
 ip address <gateway> <mascara>
 no shutdown
 exit
```

Luego habilitar la VLAN en los troncales necesarios:

```
interface GigabitEthernet0/24
 switchport trunk allowed vlan add <ID>
```

## 4. Reglas internas

- Toda VLAN nueva requiere ticket aprobado por el área de Seguridad.
- Las VLANs de **CAJEROS** y **SERVIDORES** están aisladas por ACL y firewall interno.
- La VLAN **INVITADOS** no debe enrutarse contra redes internas bajo ninguna circunstancia.

## 5. Documentación posterior

Actualizar la tabla del inventario de VLANs en este mismo documento al finalizar el cambio.
