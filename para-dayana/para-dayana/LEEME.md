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
```bash
cd para-dayana
git init
git add .
git commit -m "Página para Dayana"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/para-dayana.git
git push -u origin main
```
Luego en GitHub: Settings → Pages → Deploy from a branch → `main` / `(root)` → Save.
Tu URL será `https://TU-USUARIO.github.io/para-dayana/`.

## 5. QR en corazón
```bash
pip install qrcode pillow
python generar_qr_corazon.py https://TU-USUARIO.github.io/para-dayana/
```
Se crea `qr_corazon.png`. Pruébalo con tu celular antes de dárselo.
