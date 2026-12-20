import socket

# 1. Créer l'objet socket
socket_server = socket.socket()
# 2. Lier le serveur à une adresse IP et à un port
socket_server.bind(("localhost", 8888))
# 3. Le serveur commence à écouter le port
# 1 = nombre de connexions acceptées, les autres attendent
socket_server.listen(1)
# 4. Accepter la connexion d'un client
conn, address = socket_server.accept()
# accept() est bloquante: tant qu'aucun client ne se connecte.
# le programme reste bloqué sur cette ligne.
# Elle renvoie un tuple de 2 éléments: (conn, address)
print(f"Connexion reçue du client {address}.")