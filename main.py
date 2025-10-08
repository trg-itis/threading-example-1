import threading
import time

def task(name, duration):
    print(f"Esecuzione di {name}...")
    time.sleep(duration)
    print(f"{name} completato.")

tasks = [
    ("Autenticazione utente", 2),
    ("Salvataggio dati", 3),
    ("Aggiornamento dashboard", 4)
]

threads = []

start = time.time()
for name, duration in tasks:
    t = threading.Thread(target=task, args=(name, duration))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
end = time.time()

print(f"Tempo totale: {round(end - start, 2)}s")
