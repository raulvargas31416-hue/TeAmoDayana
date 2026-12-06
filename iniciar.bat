@echo off
echo Abriendo la pagina en http://localhost:8000  (cierra esta ventana para detener)
start http://localhost:8000
python -m http.server 8000
