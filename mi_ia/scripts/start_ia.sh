#!/data/data/com.termux/files/usr/bin/bash

MODEL_DIR="$HOME/mi_ia/modelos"
LOG_DIR="$HOME/mi_ia/logs"

mkdir -p "$LOG_DIR"

# TURBO
nohup ~/llama.cpp/build/bin/llama-server \
    -m $MODEL_DIR/turbo.gguf \
    -c 2048 -t 4 \
    > $LOG_DIR/turbo.log 2>&1 &

# RAPIDO
nohup ~/llama.cpp/build/bin/llama-server \
    -m $MODEL_DIR/rapido.gguf \
    -c 4096 -t 4 \
    --port 8081 \
    > $LOG_DIR/rapido.log 2>&1 &

# GENERAL
nohup ~/llama.cpp/build/bin/llama-server \
    -m $MODEL_DIR/general.gguf \
    -c 4096 -t 4 \
    --port 8082 \
    > $LOG_DIR/general.log 2>&1 &

# RAZONAR
nohup ~/llama.cpp/build/bin/llama-server \
    -m $MODEL_DIR/razonar.gguf \
    -c 4096 -t 4 \
    --port 8083 \
    > $LOG_DIR/razonar.log 2>&1 &

echo "Todos los modelos iniciados."
