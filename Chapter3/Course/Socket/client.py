import socket

# 1. Créer l'objet socket
socket_client = socket.socket()
# 2. Se connect au serveur
socket_client.connect(("localhost", 8888))
# 3. Envoyer un message
# La boucle infinie permet
# d'envoyer des messages en continu au serveur
# 4. Recevoir la réponse
while True:
    send_msg = input("Veuillez saisir le message à envoyer: ")
    if send_msg == 'exit':
        # Un mot spécial permet de sortir de la boucle
        break
    # Le message doit être encodé en octet (UTF-8)
    socket_client.send(send_msg.encode("UTF-8"))
    # recv est bloquante: elle attend la réponse du serveur
    recv_data = socket_client.recv(1024)
    # Le message reçu doit être décodé en châine (UTF-8)
    print("Réponse du serveur :" + recv_data.decode('UTF-8'))

# 5. Fermer la connexion
socket_client.close()