# Maintenance conditionnelle d'un moteur de convoyeur

Projet IoT industriel du groupe **G1**, sujet 1 : surveiller un moteur de convoyeur afin de repérer les signes de panne avant qu'un roulement ne casse.

> **État du projet :** la simulation a été réalisée. Le code de simulation et les autres éléments de la chaîne doivent encore être déposés ici et leur fonctionnement documenté au fur et à mesure. Les cases de suivi ci-dessous ne sont pas des preuves de réalisation.

## Équipe et rôles

| Membre | Rôle principal |
|---|---|
| SAPANGOYE GARCIA | Responsable réseau |
| KOUMBA SANFO | Responsable nœud et capteurs |
| JDD (nom complet à préciser) | Chef de projet / intégrateur |
| MOUSSA | Responsable supervision |

Chaque membre utilise son propre compte GitHub pour déposer sa contribution et renseigne le journal de contribution.

## Architecture

La chaîne prévue est :

**Simulation du poste → MQTT → traitement et alertes Node-RED → dashboard et historique CSV**

Le simulateur remplace les capteurs et le nœud ESP32. Le système surveille trois grandeurs :

| Grandeur | Unité | Seuil d'alerte initial |
|---|---:|---:|
| Température (`temp`) | °C | > 70 °C |
| Vibration (`vib`) | mm/s | > 7,1 mm/s |
| Courant (`courant`) | A | > 4,8 A |

Une alerte « hors ligne » doit également être visible si le nœud cesse de publier.

## Topics MQTT

Groupe : `g1` · Poste : `convoyeur` · Racine : `mundiapolis/2aci/indus/g1/convoyeur`

| Topic | Contenu |
|---|---|
| `mundiapolis/2aci/indus/g1/convoyeur/temp` | Mesure de température en JSON |
| `mundiapolis/2aci/indus/g1/convoyeur/vib` | Mesure de vibration en JSON |
| `mundiapolis/2aci/indus/g1/convoyeur/courant` | Mesure de courant en JSON |
| `mundiapolis/2aci/indus/g1/convoyeur/etat` | État `online` / `offline` (retenu, avec testament MQTT) |
| `mundiapolis/2aci/indus/g1/convoyeur/cmd` | Commande envoyée au poste |
| `mundiapolis/2aci/indus/g1/convoyeur/alerte/temp` | Alerte de température publiée par Node-RED |
| `mundiapolis/2aci/indus/g1/convoyeur/alerte/vib` | Alerte de vibration publiée par Node-RED |
| `mundiapolis/2aci/indus/g1/convoyeur/alerte/courant` | Alerte de courant publiée par Node-RED |

Les trames de mesure suivent le format du module :

```json
{
  "groupe": "G1",
  "grandeur": "temp",
  "valeur": 45.14,
  "unite": "C",
  "ts_ms": 2002,
  "seq": 1
}
```

## Prérequis

- Python 3
- Node.js LTS et npm, pour lancer Node-RED
- Une connexion Internet pour joindre le broker MQTT indiqué dans la configuration

## Lancement de la simulation

Déposer le fichier de simulation fourni pour le cours dans `noeud/projet_simulateur.py`, puis, depuis la racine du dépôt :

```bash
python -m pip install -r requirements.txt
python noeud/projet_simulateur.py
```

Dans le terminal du simulateur, saisir `defaut` pour simuler une dérive, `ok` pour revenir à la normale et `q` pour quitter proprement. Les mesures sont publiées environ toutes les deux secondes, selon le simulateur du cours.

## Lancement de Node-RED

Installer Node.js LTS, puis Node-RED si nécessaire :

```bash
npm install -g node-red
node-red
```

Ouvrir <http://127.0.0.1:1880>, importer le flux du cours, configurer les topics pour `g1/convoyeur`, vérifier les seuils ci-dessus et cliquer sur **Deploy**. Le flux exporté par l'équipe devra être enregistré dans `nodered/`. Si le dashboard est utilisé, installer le module `@flowfuse/node-red-dashboard` depuis le gestionnaire de palette Node-RED.

Deux flux sont disponibles dans ce dépôt :

- `nodered/projet_flux_nodered.json` : flux simple avec mesures, alertes et commandes.
- `nodered/flux_complet_sujet1.json` : version avec dashboard, moyenne mobile, tendances et historique CSV.

## Vérifications et exigences de la démonstration

- [ ] Voir les trois grandeurs passer de la simulation à Node-RED via MQTT.
- [ ] Vérifier le format JSON et les topics normalisés.
- [ ] Déclencher puis lever au moins deux alertes; vérifier leur publication sur `.../alerte/<grandeur>`.
- [ ] Arrêter le simulateur et vérifier l'état `offline` publié par le testament MQTT.
- [ ] Envoyer une commande sur `.../cmd` et montrer son effet sur le poste simulé.
- [ ] Afficher un dashboard lisible par un technicien.
- [ ] Enregistrer les mesures dans un fichier CSV ou une base pendant au moins 10 minutes.
- [ ] Faire une capture ou conserver un extrait de preuve pour le journal de contribution.

Ne cocher ces éléments qu'après les avoir testés. Les seuils de départ sont ceux du cahier des charges; les résultats doivent être confirmés pendant les essais de bout en bout.

## Organisation du dépôt et livrables

```text
.
├── README.md
├── noeud/       # simulateur ou code ESP32
├── nodered/     # flux Node-RED exporté en JSON
└── docs/        # cahier des charges, architecture, preuves et livrables
```

À ajouter au dépôt au fur et à mesure :

- `docs/cahier-des-charges.pdf` : cahier des charges final.
- `docs/architecture.png` ou `docs/architecture.pdf` : schéma des cinq couches avec les composants, topics et flux.
- `nodered/flux-convoyeur.json` : export du flux Node-RED.
- `docs/historique.csv` : exemple d'historique d'au moins 10 minutes.
- `docs/rapport.pdf` : rapport final de 4 à 6 pages.
- `docs/slides.pdf` : présentation de 10 diapositives maximum.
- `docs/video-demo.mp4` : vidéo de secours de 60 à 90 secondes.
- Le journal de contribution est tenu dans un tableur partagé par l'équipe; le fichier `docs/journal-contributions.csv` peut servir de modèle.

Le dépôt doit rester privé. Inviter chaque membre et l'enseignant dans **Settings → Collaborators**. Pour contribuer depuis le site GitHub : ouvrir le dépôt, choisir **Add file → Upload files**, déposer les fichiers, écrire un message précis (par exemple `Ajout du flux Node-RED`) puis valider avec **Commit changes**. Chaque étudiant doit effectuer ses propres commits avec son compte et inscrire une preuve (commit, capture ou photo), la tâche et la durée dans le journal.

## Broker MQTT et confidentialité

Si vous utilisez le broker public HiveMQ du cours, les topics et messages ne sont pas privés, même si le dépôt GitHub est privé. N'y publiez ni mot de passe, ni donnée personnelle ou confidentielle. Utilisez le broker local de la salle si le broker public n'est pas accessible.

## Échéances du cahier des charges

| Jalon | Date | Éléments principaux |
|---|---|---|
| J2 — Point d'étape | 6 décembre 2026 | Chaîne simulation → broker → Node-RED et journal semaine 1 |
| J3 — Point d'étape | 13 décembre 2026 | Deux alertes, dashboard, historisation et journal semaine 2 |
| J4 — Soutenance | 16 décembre 2026 | Présentation, démonstration et questions individuelles |
| J5 — Dépôt final | 18 décembre 2026 à 20 h | Dépôt v1.0, rapport, slides, vidéo, cahier des charges final et journal complet |
