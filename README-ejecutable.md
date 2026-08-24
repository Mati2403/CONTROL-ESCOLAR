# Ejecutable para uso interno

## Qué hace
Este proyecto ya queda preparado para abrirse desde otras computadoras dentro de la misma red local.

## Cómo usarlo
1. Copia la carpeta torneo-padel a la computadora destino.
2. Ejecuta start.bat.
3. La app quedará disponible en:
   - http://localhost:3000
   - http://<IP-de-la-computadora>:3000

## Requisitos
- Windows
- Node.js instalado
- Que el firewall permita el puerto 3000

## Si quieres que se abra como un ejecutable real
Puedes convertirlo en un .exe con herramientas como:
- pkg
- electron-builder
- nativefier

Ejemplo con pkg:

```powershell
npm install -g pkg
pkg . --targets node18-win-x64 --output torneo-padel.exe
```
