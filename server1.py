import socket
from collections import Counter
from pathlib import Path

HOST = "127.0.0.1"
PORT = 5000

BASE_DIR = Path(__file__).parent

SERVER1_FILE = BASE_DIR / "Server1" / "data.txt"
SERVER2_FILE = BASE_DIR / "Server2" / "data.txt"


def ucitaj_redove(putanja):
    with open(putanja, "r", encoding="utf-8") as fajl:
        return [red.strip() for red in fajl if red.strip()]


def pronadji_redove_za_slanje(redovi_server1, redovi_server2):
    brojac_server2 = Counter(redovi_server2)
    redovi_za_slanje = []

    for red in redovi_server1:
        if brojac_server2[red] > 0:
            brojac_server2[red] -= 1
        else:
            redovi_za_slanje.append(red)

    return redovi_za_slanje


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

poruka = client.recv(1024).decode("utf-8")
print(poruka)

redovi_server1 = ucitaj_redove(SERVER1_FILE)
redovi_server2 = ucitaj_redove(SERVER2_FILE)

redovi_za_slanje = pronadji_redove_za_slanje(redovi_server1, redovi_server2)

print("\nRedovi koje Server1 treba da pošalje Server2:")

if len(redovi_za_slanje) == 0:
    print("Server2 već ima sve redove.")
else:
    for red in redovi_za_slanje:
        print(red)

client.close()