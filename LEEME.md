# Página de amor para Dayana 🌹

## 1. Contenido de la carpeta
```
para-dayana/
├── index.html              ← la página (todo el diseño está aquí)
├── assets/                 ← pon aquí canción, portada y fotos (ver assets/LEEME.txt)
├── generar_qr_corazon.py   ← crea el QR en forma de corazón
├── iniciar.bat / iniciar.sh← abren la página en tu computador
└── .gitignore
```

## 2. Probarla en tu computador (antes de subir)
Necesitas Python instalado (python.org).
- **Windows:** doble clic en `iniciar.bat`.
- **Mac / Linux:** en la terminal, `./iniciar.sh`.
- Se abre http://localhost:8000. No abras `index.html` con doble clic: la música y las imágenes funcionan mejor así.
- Prueba también en el celular: conéctalo al mismo WiFi y abre `http://IP-DE-TU-PC:8000`.

## 3. Personalizar (al inicio del `<script>` en index.html)
`trackTitle`, `trackArtist`, `startDate` (14 de nov) y `messages`.

## 4. Subir a GitHub
Sube la carpeta a un repositorio de GitHub (por ejemplo, `para-dayana`) y activa GitHub Pages:
```bash
cd para-dayana
git init
git add .
git commit -m "Página para Dayana"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/para-dayana.git
git push -u origin main
```
En GitHub: **Settings → Pages → Deploy from a branch → `main` / `(root)` → Save**. Espera a que Pages publique el sitio y abre la URL que muestra esa sección. Para un repositorio llamado `para-dayana`, normalmente será `https://TU-USUARIO.github.io/para-dayana/`.

## 5. Generar el QR en corazón
Primero confirma que la dirección pública abre la página en tu celular. Después, desde esta carpeta, instala la dependencia y genera el QR usando exactamente esa dirección:
```bash
python -m pip install "qrcode[pil]"
python generar_qr_corazon.py https://TU-USUARIO.github.io/para-dayana/
```
Se crea `qr_corazon.png` junto a este archivo. El PNG está excluido de Git intencionalmente: no hace falta volver a subirlo para que funcione el sitio. Escanéalo y verifica que abra la página publicada antes de imprimirlo o compartirlo.
