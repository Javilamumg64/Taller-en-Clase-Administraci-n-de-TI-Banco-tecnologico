# Procedimiento 01 — Configuración del Router Core

**Versión:** 1.0  
**Última actualización:** 2026-05-03  
**Autor:** Equipo de Redes — Banco Tecnológico  
**Criticidad:** ALTA 🔴

---

## 1. Propósito

Establecer los pasos estandarizados para configurar el router core del data center principal, asegurando consistencia, trazabilidad y reducción de errores humanos.

## 2. Alcance

Aplica al router core ubicado en el rack A1 del data center principal y a su equipo redundante en el sitio de contingencia.

## 3. Pre-requisitos

- Acceso por consola serial o SSH con credenciales del rol `netadmin`.
- Respaldo previo de la configuración actual (ver `02-respaldo-configuraciones.md`).
- Ventana de mantenimiento aprobada por el comité de cambios.

## 4. Procedimiento paso a paso

### 4.1 Conexión inicial

```bash
ssh netadmin@10.0.0.1
enable
configure terminal
```

### 4.2 Configuración de hostname y dominio

```
hostname CORE-01-BANCO
ip domain-name banco-tecnologico.local
```

### 4.3 Configuración de interfaces principales

```
interface GigabitEthernet0/0
 description Enlace_a_Firewall_Perimetral
 ip address 10.10.0.1 255.255.255.252
 no shutdown
!
interface GigabitEthernet0/1
 description Enlace_MPLS_Sucursales
 ip address 10.20.0.1 255.255.255.0
 no shutdown
```

### 4.4 Configuración de protocolos de enrutamiento

```
router ospf 100
 router-id 1.1.1.1
 network 10.10.0.0 0.0.0.3 area 0
 network 10.20.0.0 0.0.0.255 area 1
```

### 4.5 Validación

Ejecutar y guardar la salida de los siguientes comandos:

- `show ip interface brief`
- `show ip ospf neighbor`
- `show running-config | include hostname`

### 4.6 Guardado y respaldo

```
copy running-config startup-config
```

Posteriormente correr el script `backup_configs.sh` (ver `docs/scripts/`).

## 5. Riesgos y consideraciones

- Una mala configuración de OSPF puede generar bucles o pérdida total de conectividad entre sucursales.
- **NUNCA** aplicar cambios sin tener acceso fuera de banda (consola).

## 6. Referencias

- Cisco IOS Configuration Guide.
- Política interna POL-RED-007 "Gestión de cambios en equipos de red".
