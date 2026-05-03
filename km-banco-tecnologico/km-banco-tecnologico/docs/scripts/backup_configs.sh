#!/bin/bash
# =============================================================================
# Script:    backup_configs.sh
# Propósito: Respalda automáticamente las configuraciones de los equipos de
#            red del Banco Tecnológico y las versiona en un repositorio Git.
# Autor:     Equipo de Redes — Banco Tecnológico
# Versión:   1.0
# Uso:       ./backup_configs.sh
# Cron:      0 2 * * * /opt/scripts/backup_configs.sh >> /var/log/backup.log 2>&1
# =============================================================================

set -euo pipefail

# --- Configuración ---
INVENTORY_FILE="/opt/scripts/inventario_equipos.txt"   # Lista de IPs/hostnames
BACKUP_DIR="/var/backups/red"
DATE=$(date +%Y%m%d_%H%M%S)
SSH_USER="netadmin"
LOG_FILE="/var/log/backup_red.log"
EMAIL_NOTIF="redes@banco-tecnologico.local"

# --- Funciones ---
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

backup_equipo() {
    local equipo=$1
    local archivo="$BACKUP_DIR/${equipo}_${DATE}.cfg"

    log "Respaldando $equipo ..."
    if ssh -o ConnectTimeout=10 -o StrictHostKeyChecking=no \
           "${SSH_USER}@${equipo}" "show running-config" > "$archivo" 2>/dev/null; then
        log "  ✔ Respaldo exitoso: $archivo"
        return 0
    else
        log "  ✘ ERROR al respaldar $equipo"
        return 1
    fi
}

# --- Flujo principal ---
mkdir -p "$BACKUP_DIR"
log "===== Inicio de respaldo programado ====="

errores=0
while IFS= read -r equipo; do
    [[ -z "$equipo" || "$equipo" =~ ^# ]] && continue
    backup_equipo "$equipo" || ((errores++))
done < "$INVENTORY_FILE"

# --- Versionado en Git ---
cd "$BACKUP_DIR"
git add . >/dev/null 2>&1
git commit -m "Backup automático $DATE" >/dev/null 2>&1 || log "Sin cambios para commitear"

# --- Notificación ---
if [ "$errores" -gt 0 ]; then
    echo "Hubo $errores errores en el respaldo del $DATE. Revisar $LOG_FILE." \
        | mail -s "[ALERTA] Backup de red con errores" "$EMAIL_NOTIF"
fi

log "===== Fin del respaldo (errores: $errores) ====="
exit "$errores"
