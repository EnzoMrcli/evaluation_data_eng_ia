# Rendu evaluation_data_eng_ia

Ce dépôt contient mon rendu de devoir pour l'évaluation.

Le dépôt inclut deux sous-projets indépendants :

- `nlp_project/` : pipeline NLP (extraction et nettoyage de texte depuis des PDF) et une API FastAPI pour manipuler les résultats et effectuer des opérations CRUD. Le projet utilise MongoDB pour stocker les données extraites. Un environnement conteneurisé (Docker / docker-compose) est fourni pour faciliter le déploiement.
- `vision_project/` : script de traitement vidéo qui superpose un logo sur chaque image d'une vidéo. Possibilité de choisir la position (haut-droite ou bas-droite), la transparence et le mode d'exécution (single / multi-processing).

Important : les instructions détaillées pour tester chaque programme se trouvent dans les README dédiés à chaque sous-dossier (`nlp_project/README.md` et `vision_project/README.md`). Ce fichier racine donne une vue d'ensemble, des commandes d'usage rapide et les attentes / livrables.

## Structure du dépôt

- `nlp_project/` : application FastAPI, scripts d'extraction PDF, configuration Docker, `requirements.txt`.
- `vision_project/` : scripts de traitement vidéo dans `src/`, `requirements.txt`, dossiers `data/` (données d'entrée) et `output/` (résultats).

## Exigences générales

- Python 3.10+
- Docker & Docker Compose
- Les dépendances Python sont listées dans `nlp_project/requirements.txt` et `vision_project/requirements.txt`.

## Rendu attendu

Livrables fournis dans ce dépôt :

- Code exécutable pour la partie NLP et la partie Vision.
- Un exemple de vidéo de sortie (logo appliqué) se trouve dans `vision_project/output/` après exécution du script.
- Captures d'écran / extractions de la partie NLP (voir `nlp_project/README.md` pour l'emplacement et les exemples).

## Où trouver la documentation détaillée

- `nlp_project/README.md` : instructions pas-à-pas pour lancer l'API, démarrer Mongo (docker-compose), envoyer des PDF, consulter les données extraites, et exemples de requêtes.
- `vision_project/README.md` : guide d'utilisation du script vidéo, explication des paramètres, et emplacement des fichiers de sortie.

## Dépendances

- Voir `nlp_project/requirements.txt` et `vision_project/requirements.txt` pour les listes complètes des librairies et versions utilisées.