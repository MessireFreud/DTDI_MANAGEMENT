# SIOU

Système Intelligent d'Orientation des Usagers est un chatbot d'orientation administrative pour le Ministère de la Transformation Digitale et de l'Innovation (MTDI), conçu pour aider l'usager à identifier la bonne direction, le bon interlocuteur et la bonne procédure avant toute démarche formelle.

Concepteurs : AFOUDA Andréa et BOKOSSA Freud-Arthur.

## 1. Titre du Projet et Présentation Générale

**SIOU** est un assistant conversationnel institutionnel qui fournit une première couche d'orientation administrative à partir des données officielles du secteur numérique béninois.

L'application a été pensée comme un outil d'appui à l'usager. Elle n'exécute pas les démarches administratives à la place des services publics, mais aide à comprendre quelle structure contacter, quel service solliciter et dans quel cadre formuler la demande.

Cette documentation décrit l'état courant du projet sur la branche `main` du dépôt `MessireFreud/DTDI_MANAGEMENT`.

## 2. Contexte du Projet

Le projet répond à une difficulté fréquente dans les administrations publiques : l'usager ne sait pas toujours à quelle structure s'adresser ni quel service est compétent pour traiter sa demande. Le chatbot permet donc de réduire les erreurs d'aiguillage en proposant une orientation contextualisée à partir d'un corpus documentaire institutionnel.

La solution a été développée dans un contexte académique et technique autour d'une architecture RAG (Retrieval-Augmented Generation). Le principe consiste à interroger une base documentaire, à récupérer les passages pertinents puis à transmettre ce contexte à un modèle de langage pour produire une réponse orientée service public.

Le projet s'appuie sur :

- une interface web réalisée avec Streamlit ;
- une couche de recherche sémantique fondée sur LangChain et FAISS ;
- des embeddings multilingues fournis par Hugging Face ;
- un modèle de génération de texte exposé via l'API Hugging Face Inference.

## 3. Architecture et Structure des Fichiers

L'arborescence ci-dessous correspond à la branche `main`.

```text
DTDI_MANAGEMENT/
├── app.py
├── main_freud.py
├── utils.py
├── requirements.txt
├── README.md
├── memory.json
├── .gitignore
├── .env
├── .streamlit/
│   └── secrets.toml
├── data/
│   └── infos.md
└── __pycache__/
```

### Rôle des fichiers et répertoires

- `app.py` : point d'entrée de l'application Streamlit. Il gère l'interface utilisateur, le style visuel, l'historique des messages et l'appel à la fonction `ask()`.
- `main_freud.py` : couche métier principale. Ce module prépare le prompt système, filtre les salutations, détecte les tentatives d'injection de prompt, construit le contexte documentaire et interroge le modèle Hugging Face.
- `utils.py` : couche de préparation du contexte. Le fichier découpe `data/infos.md`, crée les fragments textuels, construit l'index vectoriel FAISS et récupère les passages les plus pertinents par similarité.
- `data/infos.md` : base documentaire principale. Ce fichier regroupe les informations institutionnelles sur la Direction de la Digitalisation, la Direction du Numérique, l'ASIN et la SBIN.
- `requirements.txt` : liste des dépendances Python nécessaires à l'exécution du projet.
- `.streamlit/secrets.toml` : stockage des secrets d'exécution, en particulier le jeton Hugging Face utilisé par l'application.
- `.env` : fichier d'environnement local chargé au démarrage par `python-dotenv`.
- `memory.json` : fichier auxiliaire conservé dans le dépôt pour des usages internes de développement ou de traçage.
- `.gitignore` : règles d'exclusion Git pour éviter de versionner les fichiers temporaires, les secrets et les artefacts générés automatiquement.
- `README.md` : documentation principale du projet.
- `__pycache__/` : répertoire généré automatiquement par Python ; il ne doit pas être versionné.

## 4. Flux de l'Application (Workflow)

1. L'utilisateur saisit une demande dans l'interface Streamlit.
2. `app.py` transmet la requête à la fonction `ask()` définie dans `main_freud.py`.
3. `main_freud.py` applique les contrôles de base : message vide, longueur excessive, salutations et détection d'injection de prompt.
4. Si la requête est valide, `build_context()` dans `utils.py` interroge l'index vectoriel construit sur `data/infos.md`.
5. Les cinq passages les plus pertinents sont regroupés en un contexte textuel.
6. Le prompt système combine les consignes métier, le contexte documentaire et la question de l'usager.
7. Le modèle `meta-llama/Llama-3.1-8B-Instruct` hébergé via Hugging Face génère la réponse.
8. La réponse est affichée dans l'interface avec un rendu conversationnel sobre et institutionnel.

## 5. Technologies et Prérequis

### Langages et frameworks

- Python 3.10 ou supérieur
- Streamlit

### IA et recherche documentaire

- Hugging Face Inference API
- LangChain
- LangChain Community
- LangChain Text Splitters
- LangChain Hugging Face
- FAISS

### Modèles utilisés

- Modèle de génération : `meta-llama/Llama-3.1-8B-Instruct`
- Modèle d'embedding : `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`

### Dépendances Python principales

- `streamlit`
- `huggingface_hub`
- `python-dotenv`
- `langchain`
- `langchain-community`
- `langchain-text-splitters`
- `langchain-huggingface`
- `faiss-cpu`

### Prérequis fonctionnels

- un compte Hugging Face avec un jeton d'accès valide ;
- un fichier `.streamlit/secrets.toml` correctement configuré ;
- le fichier `data/infos.md` présent et lisible ;
- un environnement Python compatible avec les dépendances du projet.

## 6. Installation et Configuration

### 6.1. Cloner le dépôt

```bash
git clone https://github.com/MessireFreud/DTDI_MANAGEMENT.git
cd DTDI_MANAGEMENT
```

### 6.2. Créer un environnement virtuel

```bash
python -m venv .venv
```

Activation sous Windows PowerShell :

```bash
.venv\Scripts\Activate.ps1
```

### 6.3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 6.4. Configurer les secrets Streamlit

Créer ou compléter le fichier `.streamlit/secrets.toml` avec le contenu suivant :

```toml
TOKEN = "votre_token_hugging_face"
```

### 6.5. Vérifier la base documentaire

Le fichier `data/infos.md` doit rester présent, car il constitue la base documentaire interrogée par le moteur RAG.

## 7. Utilisation

### Lancer l'application

```bash
streamlit run app.py
```

### Utilisation de base

1. Ouvrir l'application dans le navigateur.
2. Poser une question liée au MTDI, à la Direction du Numérique, à la Direction de la Digitalisation, à l'ASIN ou à la SBIN.
3. Laisser le système récupérer le contexte documentaire le plus pertinent.
4. Lire la réponse générée et, si nécessaire, reformuler la demande pour obtenir une orientation plus précise.

### Exemples de requêtes utiles

- Quelle direction doit traiter une demande d'audience ?
- Quel service s'occupe des usages numériques ?
- Qui contacter pour une question liée à la connectivité ou aux infrastructures numériques ?
- Quelle est la différence entre la Direction du Numérique et l'ASIN ?

## 8. Remarques Techniques

- Le projet met en œuvre une logique de type RAG : la réponse repose d'abord sur le contexte récupéré dans la base documentaire avant d'être générée par le modèle de langage.
- Les salutations simples et les entrées vides sont traitées avant l'appel au modèle.
- Les tentatives d'injection de prompt sont filtrées explicitement dans `main_freud.py`.
- Le style visuel de l'interface a été conçu pour rester sobre, institutionnel et cohérent avec un assistant administratif.

## 9. Perspectives d'Amélioration

- Structurer davantage le corpus documentaire afin d'améliorer la précision des réponses.
- Ajouter des sources complémentaires validées par le ministère.
- Introduire des tests automatisés sur la chaîne de récupération et de génération.
- Externaliser certains paramètres de configuration pour simplifier le déploiement.
- Enrichir la journalisation pour faciliter le suivi fonctionnel et technique.

## 10. Licence et Usage

Ce dépôt a été élaboré dans un cadre pédagogique et de prototypage. Toute réutilisation dans un contexte institutionnel doit être validée par les responsables du projet et par les détenteurs des sources documentaires intégrées.
