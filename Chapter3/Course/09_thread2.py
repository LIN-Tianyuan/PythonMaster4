import threading
import time

def sing():
    while True:
        print("Je chante.")
        time.sleep(1)

def dance(msg):
    while True:
        print(msg)
        time.sleep(1)

sing_thread = threading.Thread(target=sing)
dance_thread = threading.Thread(target=dance, kwargs={"msg": "Je danse."})

sing_thread.start()
dance_thread.start()

# Thread(target=func) crée le thread, start() le démarre.
# Exécution parallèle: Faire plusieurs tâches différentes en même temps.