import json
import random
import threading
import time
import paho.mqtt.client as mqtt

# --- CONFIGURATION DU POSTE (À adapter si votre numéro de groupe change) ---
BROKER = "broker.hivemq.com"
PORT = 1883
GROUPE = "g1"           # Ex: g1, g2... (sera mis en majuscules dans le JSON)
POSTE = "convoyeur"     # Minuscules, sans espace
RACINE = f"mundiapolis/2aci/indus/{GROUPE}/{POSTE}"

etat_defaut = False
en_cours = True
seq = 0

def on_connect(client, userdata, flags, reason_code, properties=None):
    print(f"MQTT {BROKER}:{PORT} ... OK (sujet 1 Maintenance conditionnelle d'un moteur de convoyeur — racine {RACINE})")
    # Publication de l'état 'online' en message retenu (Exigence E4)
    client.publish(f"{RACINE}/etat", "online", qos=1, retain=True)
    # Abonnement au topic de commande retour (Exigence E7)
    client.subscribe(f"{RACINE}/cmd")

def on_message(client, userdata, msg):
    commande = msg.payload.decode("utf-8", errors="ignore").strip()
    print(f"\n<- {msg.topic}: {commande}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
# Configuration du testament MQTT (LWT) : si le script coupe brutalement, passe à 'offline'
client.will_set(f"{RACINE}/etat", "offline", qos=1, retain=True)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, keepalive=15)
client.loop_start()

def boucle_publication():
    global seq
    t_debut = time.time()
    temp, vib, courant = 45.0, 2.2, 3.1

    while en_cours:
        seq += 1
        ts_ms = int((time.time() - t_debut) * 1000)

        if etat_defaut:
            # Dérive progressive vers le défaut (seuils : temp > 70°C, vib > 7.1 mm/s, courant > 4.8 A)
            temp = min(82.0, temp + random.uniform(2.5, 4.5))
            vib = min(10.5, vib + random.uniform(0.7, 1.3))
            courant = min(5.8, courant + random.uniform(0.25, 0.45))
        else:
            # Retour vers les valeurs nominales normales
            temp = max(44.0, temp - 3.5) + random.uniform(-0.4, 0.4)
            vib = max(2.1, vib - 0.9) + random.uniform(-0.15, 0.15)
            courant = max(3.0, courant - 0.3) + random.uniform(-0.08, 0.08)

        mesures = [
            ("temp", round(temp, 2), "C"),
            ("vib", round(vib, 2), "mm/s"),
            ("courant", round(courant, 2), "A"),
        ]

        for grandeur, valeur, unite in mesures:
            trame = {
                "groupe": GROUPE.upper(),
                "grandeur": grandeur,
                "valeur": valeur,
                "unite": unite,
                "ts_ms": ts_ms,
                "seq": seq
            }
            topic = f"{RACINE}/{grandeur}"
            payload = json.dumps(trame)
            client.publish(topic, payload, qos=0)
            print(f"-> {topic} {payload}")

        time.sleep(2)

threading.Thread(target=boucle_publication, daemon=True).start()

print("Commandes disponibles : tapez 'defaut' + Entrée, 'ok' + Entrée, ou 'q' + Entrée pour quitter.")
try:
    while en_cours:
        cmd = input().strip().lower()
        if cmd == "defaut":
            etat_defaut = True
            print(">>> Simulation DÉFAUT activée (température, vibration et courant montent)...")
        elif cmd == "ok":
            etat_defaut = False
            print(">>> Retour à la normale activé...")
        elif cmd == "q":
            en_cours = False
except KeyboardInterrupt:
    en_cours = False

client.publish(f"{RACINE}/etat", "offline", qos=1, retain=True)
client.loop_stop()
client.disconnect()
print("Simulateur arrêté proprement.")