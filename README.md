# Maintenance conditionnelle d'un moteur de convoyeur

Projet IoT industriel du groupe **G1**, sujet 1 : surveiller un moteur de convoyeur afin de repérer les signes de panne avant qu'un roulement ne casse.

> **État du dépôt :** le simulateur Python, deux exports Node-RED et le rapport technique sont disponibles dans le dépôt. Ils constituent les éléments de travail déposés, pas une preuve que toute la chaîne a été validée de bout en bout. Le rapport indique que des campagnes d’essais quantitatives restent à documenter.

## Équipe et rôles

| Membre | Rôle principal |
|---|---|
| SAPANGOYE GARCIA | Responsable réseau |
| KOUMBA SANFO | Responsable nœud et capteurs |
| JDD (nom complet à préciser) | Chef de projet / intégrateur |
| MOUSSA | Responsable supervision |
| LOBA Ervine | Responsable documentation |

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

Depuis la racine du dépôt, installer la dépendance et lancer le simulateur :

```bash
python -m pip install -r requirements.txt
python noeud/projet_simulateur.py
```

Dans le terminal du simulateur, saisir `defaut` pour simuler une dérive, `ok` pour revenir à la normale et `q` pour quitter proprement. Les mesures synthétiques sont publiées environ toutes les deux secondes. Les commandes MQTT reçues sont actuellement affichées dans le terminal, mais ne changent pas le comportement du simulateur.

## Lancement de Node-RED

Installer Node.js LTS, puis Node-RED si nécessaire :

```bash
npm install -g node-red
node-red
```

Ouvrir <http://127.0.0.1:1880>, choisir **Import** et importer un des fichiers JSON ci-dessous, puis cliquer sur **Deploy**. Le flux complet utilise `@flowfuse/node-red-dashboard` (à installer depuis le gestionnaire de palette Node-RED).

Deux flux sont disponibles dans ce dépôt :

- `nodered/projet_flux_nodered.json` : flux simple avec mesures, alertes et commandes.
- `nodered/flux_complet_sujet1.json` : version avec dashboard, moyenne mobile, tendances et historique CSV.

**À harmoniser avant une démonstration intégrée :** le rapport utilise la racine MQTT `mundiapolis/2aci/indus/g1/convoyeur1/`, tandis que le simulateur et les deux flux de ce dépôt utilisent `mundiapolis/2aci/indus/g1/convoyeur/`. Le simulateur produit des valeurs synthétiques ; il ne remplace pas la validation avec les capteurs physiques.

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

Les captures d'écran et vidéos de démonstration sont regroupées dans le dossier [`preuves/`](./preuves/README.md).

```text
.
├── README.md
├── noeud/       # simulateur ou code ESP32
├── nodered/     # flux Node-RED exporté en JSON
├── docs/        # cahier des charges, architecture et livrables
└── preuves/     # captures d'écran et vidéos de démonstration
```

Éléments déjà déposés :

- `noeud/projet_simulateur.py` : simulateur MQTT avec mode défaut.
- `nodered/projet_flux_nodered.json` : flux de réception, alertes et commandes.
- `nodered/flux_complet_sujet1.json` : flux avec interface, traitement et historique CSV.
- `docs/Rapport_Projet_Maintenance_Conditionnelle_Convoyeur_G1_V2.docx` : rapport technique fourni par l’équipe.
- `docs/journal-contributions.csv` : modèle de journal, à compléter avec les contributions réelles.

Livrables restant à ajouter ou à compléter :

- `docs/cahier-des-charges.pdf` : cahier des charges final.
- `docs/architecture.png` ou `docs/architecture.pdf` : schéma des cinq couches avec les composants, topics et flux.
- `docs/historique.csv` : exemple d'historique d'au moins 10 minutes.
- `docs/slides.pdf` : présentation de 10 diapositives maximum.
- `docs/video-demo.mp4` : vidéo de secours de 60 à 90 secondes.

Ce dépôt étant public, son contenu est visible par tous. N’y ajoutez pas de mots de passe, données personnelles ou informations confidentielles. Chaque étudiant doit effectuer ses propres commits avec son compte et inscrire une preuve (commit, capture ou photo), la tâche et la durée dans le journal.

## Broker MQTT et confidentialité

Si vous utilisez le broker public HiveMQ du cours, les topics et messages ne sont pas privés, même si le dépôt GitHub est privé. N'y publiez ni mot de passe, ni donnée personnelle ou confidentielle. Utilisez le broker local de la salle si le broker public n'est pas accessible.

## Échéances du cahier des charges

| Jalon | Date | Éléments principaux |
|---|---|---|
| J2 — Point d'étape | 6 décembre 2026 | Chaîne simulation → broker → Node-RED et journal semaine 1 |
| J3 — Point d'étape | 13 décembre 2026 | Deux alertes, dashboard, historisation et journal semaine 2 |
| J4 — Soutenance | 16 décembre 2026 | Présentation, démonstration et questions individuelles |
| J5 — Dépôt final | 18 décembre 2026 à 20 h | Dépôt v1.0, rapport, slides, vidéo, cahier des charges final et journal complet |
