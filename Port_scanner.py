import socket
import time
from datetime import datetime

# Authorized scanning targets only
AUTHORIZED_HOSTS = {
    "127.0.0.1",
    "localhost",
    "scanme.nmap.org"
}

# Connection timeout in seconds
TIMEOUT = 1.0

# Delay between connection attempts
DELAY = 0.2


def validate_port(port):
    """Check whether a port number is valid."""

    if not isinstance(port, int):
        raise ValueError("Port must be an integer.")

    if port < 1 or port > 65535:
        raise ValueError("Port must be between 1 and 65535.")

    return True


def validate_target(host):
    """Allow only explicitly authorized targets."""

    if host not in AUTHORIZED_HOSTS:
        raise ValueError(
            "Unauthorized target. Use localhost or scanme.nmap.org."
        )


def scan_port(host, port):
    """Check whether a TCP port is open or closed."""

    try:
        # Create an IPv4 TCP socket
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as scanner:

            scanner.settimeout(TIMEOUT)

            # Attempt connection
            result = scanner.connect_ex((host, port))

            if result == 0:
                return "OPEN"
            else:
                return "CLOSED"

    except socket.timeout:
        return "FILTERED / TIMEOUT"

    except socket.gaierror:
        return "HOST RESOLUTION ERROR"

    except OSError as error:
        return f"ERROR: {error}"


def scan_ports(host, start_port, end_port):
    """Scan a specified range of TCP ports."""

    try:
        # Validate target
        validate_target(host)

        # Validate port range
        validate_port(start_port)
        validate_port(end_port)

        if start_port > end_port:
            raise ValueError(
                "Starting port cannot exceed ending port."
            )

        print("\n===================================")
        print("       PYTHON TCP PORT SCANNER")
        print("===================================")

        print(f"Target: {host}")
        print(f"Port range: {start_port}-{end_port}")
        print(f"Start time: {datetime.now()}")

        open_ports = []
        closed_ports = []
        other_ports = []

        # Scan each port in the requested range
        for port in range(start_port, end_port + 1):

            status = scan_port(host, port)

            print(f"Port {port}: {status}")

            if status == "OPEN":
                open_ports.append(port)

            elif status == "CLOSED":
                closed_ports.append(port)

            else:
                other_ports.append(port)

            # Add a delay between attempts
            time.sleep(DELAY)

        # Display summary
        print("\n========== SCAN SUMMARY ==========")

        print(f"Open ports: {open_ports}")
        print(f"Closed ports: {closed_ports}")
        print(f"Other results: {other_ports}")

        print(f"End time: {datetime.now()}")
        print("Scan completed successfully.")

    except ValueError as error:
        print(f"Input error: {error}")

    except OSError as error:
        print(f"Network error: {error}")


def main():
    """Get scanning information from the user."""

    print("PYTHON PORT SCANNER")
    print("-------------------")

    try:
        host = input(
            "Enter target (127.0.0.1 or scanme.nmap.org): "
        ).strip()

        start_port = int(input("Enter starting port: "))
        end_port = int(input("Enter ending port: "))

        scan_ports(host, start_port, end_port)

    except ValueError:
        print("Invalid input. Enter valid integer port numbers.")

    except KeyboardInterrupt:
        print("\nScanner stopped by user.")


if __name__ == "__main__":
    main()