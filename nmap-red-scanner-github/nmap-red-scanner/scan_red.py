import nmap
import socket


def obtener_ip_local():
    """
    Detecta la IP local principal del equipo.
    Usa una conexión UDP hacia 8.8.8.8 solo para identificar
    la interfaz de red activa. No envía datos reales.
    """
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip_local = s.getsockname()[0]
    except Exception:
        ip_local = "127.0.0.1"
    finally:
        s.close()
    return ip_local


def obtener_rango_corto(ip_local):
    """
    Escanea solo las primeras 30 IPs de la red.
    Es más rápido para hotspot o redes pequeñas.

    Ejemplo:
    172.20.10.2 -> 172.20.10.1-30
    """
    partes = ip_local.split(".")
    base = f"{partes[0]}.{partes[1]}.{partes[2]}"
    return f"{base}.1-30"


def escanear_red(rango):
    """
    Ejecuta un escaneo tipo ping scan con Nmap.
    No escanea puertos, solo detecta hosts activos.
    """
    scanner = nmap.PortScanner()

    argumentos = "-sn -T4 --max-retries 1 --host-timeout 5s"

    print(f"\nEscaneando rango: {rango}")
    print(f"Argumentos Nmap: {argumentos}\n")

    scanner.scan(hosts=rango, arguments=argumentos)

    print("=" * 90)
    print(f"{'IP':<18} {'MAC':<20} {'Fabricante':<25} {'Estado'}")
    print("=" * 90)

    total = 0

    for host in scanner.all_hosts():
        estado = scanner[host].state()

        mac = "No disponible"
        fabricante = "No disponible"

        if "addresses" in scanner[host]:
            if "mac" in scanner[host]["addresses"]:
                mac = scanner[host]["addresses"]["mac"]

        if "vendor" in scanner[host] and mac in scanner[host]["vendor"]:
            fabricante = scanner[host]["vendor"][mac]

        print(f"{host:<18} {mac:<20} {fabricante:<25} {estado}")
        total += 1

    print("=" * 90)
    print(f"Dispositivos encontrados: {total}")


if __name__ == "__main__":
    ip_local = obtener_ip_local()
    rango = obtener_rango_corto(ip_local)

    print(f"IP local detectada: {ip_local}")
    print(f"Rango usado: {rango}")

    escanear_red(rango)
