#!/bin/bash
set -e

set -u

set -o pipefail

# 1. Перевірка аргументів

if [ "$#" -ne 2 ] || [ ! -d "$1" ] || [ ! -d "$2" ]; then
echo "Usage: ./backup.sh <log_dir> <backup_dir>"
exit 1
fi

LOG_DIR="$1"
BACKUP_DIR="$2"

# 2. Захист від паралельного запуску

LOCK_FILE="/tmp/backup.lock"

if [ -f "$LOCK_FILE" ]; then
echo "Backup already running"
exit 1
fi

touch "$LOCK_FILE"

trap 'rm -f "$LOCK_FILE"' EXIT

# 3. Створення архіву логів

CURRENT*DATE=$(date +"%Y-%m-%d*%H-%M")
ARCHIVE*NAME="logs_backup*${CURRENT_DATE}.tar.gz"
ARCHIVE_PATH="${BACKUP_DIR}/${ARCHIVE_NAME}"

# 4. Виконання та перевірка результату

if tar -czf "$ARCHIVE_PATH" -C "$LOG_DIR" . ; then
FULL_PATH=$(readlink -f "$ARCHIVE_PATH")
echo "Backup created: $FULL_PATH"
else
echo "Backup failed"
exit 2
fi
