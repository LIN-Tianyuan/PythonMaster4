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

# Après la connexion du client
# on reçoit ses messages avec la méthode recv
while True:
    data = conn.recv(1024).decode("UTF-8")
    # recv renvoie des octets (bytes)
    # que l'on décode en châine de caractères avec UTF-8
    # La paramètre de recv est la taille du tampon (en général 1024)
    if not data or data == "exit":
        break
    print("Données reçus :", data)
    # La boucle while True permet de continuer
    # à échanger avec le client.
    # On sort de la boucle quand le client envoie exit
    # (ou quand it se déconnecte: data est alors vide)
    reply = input("Veuillez saisir votre réponse: ").encode("UTF-8")
    # Avec conn (la connexion avec ce client).
    # on répond grâce à la méthode send
    conn.send(reply)

# Fermer la connexion conn
# puis le serveur socket_server avec close()
conn.close()
socket_server.close()