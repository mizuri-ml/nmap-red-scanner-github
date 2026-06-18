# Nmap Red Scanner

Script en Python para detectar dispositivos activos dentro de una red local usando Nmap.

El programa identifica la IP local del equipo, genera automáticamente un rango corto de escaneo y muestra una tabla con:

- Dirección IP
- Dirección MAC
- Fabricante del dispositivo
- Estado del host

> Uso autorizado únicamente en redes propias, redes de laboratorio o entornos donde tengas permiso para realizar escaneos.

---

## Características

- Detección automática de la IP local.
- Escaneo rápido de las primeras 30 IPs de la red.
- Uso de Nmap en modo `-sn`, sin escaneo de puertos.
- Compatible con Windows y Linux.
- Salida en tabla desde consola.

---

## Estructura del proyecto

```text
nmap-red-scanner/
├── scan_red.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## Requisitos generales

Necesitas tener instalado:

- Python 3.10 o superior
- Nmap
- Librería `python-nmap`

---

# Instalación en Windows

## 1. Instalar Python

Descarga Python desde:

```text
https://www.python.org/downloads/
```

Durante la instalación marca la opción:

```text
Add Python to PATH
```

Para verificar:

```powershell
python --version
```

---

## 2. Instalar Nmap

Descarga Nmap para Windows desde:

```text
https://nmap.org/download.html
```

Durante la instalación deja marcada la opción para agregar Nmap al PATH.

Verifica en PowerShell:

```powershell
nmap --version
```

Si no reconoce el comando, reinicia PowerShell o reinicia el equipo.

---

## 3. Instalar dependencias de Python

Entra a la carpeta del proyecto:

```powershell
cd C:\Users\TU_USUARIO\Downloads\nmap-red-scanner
```

Instala la dependencia:

```powershell
pip install -r requirements.txt
```

---

## 4. Ejecutar el programa en Windows

```powershell
python scan_red.py
```

Ejemplo de salida:

```text
IP local detectada: 172.20.10.2
Rango usado: 172.20.10.1-30

Escaneando rango: 172.20.10.1-30
Argumentos Nmap: -sn -T4 --max-retries 1 --host-timeout 5s
```

---

# Instalación en Linux

## 1. Instalar Python y pip

En Debian, Ubuntu o derivados:

```bash
sudo apt update
sudo apt install python3 python3-pip -y
```

Verifica:

```bash
python3 --version
```

---

## 2. Instalar Nmap

```bash
sudo apt install nmap -y
```

Verifica:

```bash
nmap --version
```

---

## 3. Instalar dependencias de Python

Entra a la carpeta del proyecto:

```bash
cd ~/Downloads/nmap-red-scanner
```

Instala la dependencia:

```bash
pip3 install -r requirements.txt
```

---

## 4. Ejecutar el programa en Linux

```bash
python3 scan_red.py
```

Si quieres obtener mejor información de MAC/fabricante, ejecuta con permisos de administrador:

```bash
sudo python3 scan_red.py
```

---

# Cómo subir este proyecto a GitHub sin instalar Git

## 1. Crear repositorio

En GitHub:

1. Presiona **New repository**.
2. Escribe un nombre, por ejemplo:

```text
nmap-red-scanner
```

3. Elige **Public** o **Private**.
4. Presiona **Create repository**.

---

## 2. Subir archivos

En el repositorio vacío:

1. Presiona **uploading an existing file**.
2. Arrastra la carpeta completa del proyecto o todos los archivos.
3. Abajo, en **Commit changes**, escribe:

```text
Subida inicial del proyecto
```

4. Presiona **Commit changes**.

---

# Uso recomendado

Este script está pensado para redes pequeñas, hotspots o pruebas de laboratorio. Por defecto escanea:

```text
x.x.x.1-30
```

Ejemplo:

```text
172.20.10.2 -> 172.20.10.1-30
```

Esto evita escaneos largos en redes grandes.

---

# Posibles errores

## Error: `No module named nmap`

Instala la dependencia:

```bash
pip install python-nmap
```

En Linux:

```bash
pip3 install python-nmap
```

---

## Error: `nmap program was not found in path`

Significa que Nmap no está instalado o no está en el PATH.

Solución:

- Instala Nmap.
- Reinicia la terminal.
- Verifica con:

```bash
nmap --version
```

---

## No aparecen MAC o fabricante

Puede pasar por estas razones:

- Estás en una red diferente.
- El sistema no tiene permisos suficientes.
- El router o firewall bloquea respuestas ARP.
- En Linux prueba con:

```bash
sudo python3 scan_red.py
```

---

# Licencia

Proyecto bajo licencia MIT.
