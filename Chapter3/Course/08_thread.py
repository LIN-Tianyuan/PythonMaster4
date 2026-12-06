import threading
import time

def sing():
    while True:
        print("Je chante.")
        time.sleep(1)

def dance():
    while True:
        print("Je danse.")
        time.sleep(1)

sing_thread = threading.Thread(target=sing)
dance_thread = threading.Thread(target=dance)

sing_thread.start()
dance_thread.start()

# Un programme qui s'exécute dans le système devient un processus.
# Un processus peut contenir plusieur threads; ce sont eux qui font le travail.
# Plusieurs processus en même temps: multitâche.
# Plusieur threads d'un processus en même temps: multithreading.