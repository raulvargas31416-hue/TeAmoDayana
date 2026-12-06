#!/bin/bash
echo "Abre http://localhost:8000 en tu navegador (Ctrl+C para detener)"
(sleep 1; xdg-open http://localhost:8000 2>/dev/null || open http://localhost:8000 2>/dev/null) &
python3 -m http.server 8000
