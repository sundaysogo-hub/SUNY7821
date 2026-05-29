import requests
import socket

def get_public_ip():
    try:
        response = requests.get("https://api.ipify.org?format=json", timeout=5)
        response.raise_for_status()

        data = response.json()
        return data["ip"]

    except requests.exceptions.RequestException as e:
        return f"Error getting public IP: {e}"


def get_local_ip():
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        return local_ip

    except socket.error as e:
        return f"Error getting local IP: {e}"


if __name__ == "__main__":
    print("Public IP Address :", get_public_ip())
    print("Local Network IP  :", get_local_ip())