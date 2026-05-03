# 🏦 Sistema de Gestión del Conocimiento — Banco Tecnológico

**Proyecto académico — Administración de TI, IX Ciclo Ingeniería en Sistemas**

Repositorio que implementa un sistema básico de Gestión del Conocimiento (Knowledge Management) para el área de Redes y TI del Banco Tecnológico, con el objetivo de **reducir la dependencia del administrador senior** y acelerar la respuesta ante incidentes.

---

## 🎯 Objetivos

- Centralizar el conocimiento crítico del área de redes.
- Documentar configuraciones, scripts y procedimientos de troubleshooting.
- Habilitar la capacitación cruzada del equipo.
- Mantener un registro vivo de incidentes y sus soluciones.

---

## 📂 Estructura del repositorio

```
km-banco-tecnologico/
├── README.md                        ← Este archivo (punto de entrada)
├── docs/
│   ├── procedimientos/              ← Procedimientos de red
│   │   ├── 01-configuracion-router-core.md
│   │   ├── 02-respaldo-configuraciones.md
│   │   └── 03-gestion-vlans.md
│   ├── scripts/                     ← Scripts de automatización
│   │   ├── backup_configs.sh
│   │   └── monitor_enlaces.py
│   ├── troubleshooting/             ← Guías de diagnóstico
│   │   ├── perdida-conectividad.md
│   │   └── latencia-alta.md
│   └── incidentes/                  ← Bitácora de incidentes resueltos
│       ├── INC-001-caida-enlace-mpls.md
│       └── INC-002-saturacion-firewall.md
└── wiki/
    ├── Home.md                      ← Página principal de la wiki
    ├── Glosario.md
    └── Contactos-y-Escalamiento.md
```

---

## 🚀 Cómo usar este repositorio

1. **Para consultar un procedimiento:** ir a `docs/procedimientos/`.
2. **Ante un incidente nuevo:** primero buscar en `docs/troubleshooting/` y `docs/incidentes/`.
3. **Después de resolver un incidente:** documentarlo en `docs/incidentes/` siguiendo la plantilla.
4. **Para consultar términos o contactos:** ir a la `wiki/`.

---

## 👥 Equipo del Taller

| Rol | Responsabilidad |
|-----|-----------------|
| Líder de proyecto | Coordinación y revisión de calidad |
| Documentador 1 | Procedimientos de red |
| Documentador 2 | Scripts y troubleshooting |
| Documentador 3 | Bitácora de incidentes y wiki |

---

## 📝 Convenciones

- Todo documento se escribe en **Markdown (.md)**.
- Los nombres de archivo van en minúsculas con guiones (`-`).
- Cada incidente se identifica con un código `INC-###`.
- Todo cambio relevante se realiza por **Pull Request** y debe ser revisado por al menos un compañero.

---

## 📊 Métricas de éxito esperadas

- Reducción del tiempo medio de resolución de incidentes (MTTR).
- Disminución de la dependencia del administrador senior.
- Incremento del número de miembros capaces de resolver incidentes tipo.
