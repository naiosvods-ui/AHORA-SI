#!/usr/bin/env bash
set -e

# Arranca Ollama si no esta corriendo
if ! pgrep -x "ollama" > /dev/null; then
  echo "Iniciando Ollama..."
  nohup ollama serve > /tmp/ollama.log 2>&1 &
  sleep 3
fi

echo "Iniciando servidor de chat en http://localhost:8000 ..."
cd "$(dirname "$0")"
python3 server/app.py
