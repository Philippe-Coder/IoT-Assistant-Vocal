# IoT Assistant Vocal

Assistant vocal Python permettant de contrôler des appareils IoT (PC, smartphone Android) via des commandes vocales en français. Le projet utilise la reconnaissance vocale Google pour interpréter les commandes et exécute des actions réseau telles que le **Wake-on-LAN**, l'extinction de PC ou la connexion à distance via TeamViewer.

---

## Table des matières

1. [Fonctionnalités](#fonctionnalités)
2. [Architecture du projet](#architecture-du-projet)
3. [Prérequis](#prérequis)
4. [Installation](#installation)
5. [Configuration](#configuration)
6. [Utilisation](#utilisation)
7. [Commandes vocales disponibles](#commandes-vocales-disponibles)
8. [Journalisation (logs)](#journalisation-logs)
9. [Dépannage](#dépannage)
10. [Améliorations futures](#améliorations-futures)

---

## Fonctionnalités

- **Reconnaissance vocale en français** via l'API Google Speech Recognition.
- **Allumage d'un PC à distance** grâce au protocole Wake-on-LAN (WoL).
- **Extinction du PC local** via une commande système Windows.
- **Réveil d'un appareil Android** via une URL TeamViewer.
- **Journalisation horodatée** de toutes les actions exécutées.
- Architecture modulaire facilement extensible.

---

## Architecture du projet

```
IoT_Assistant_Vocal/
│
├── main.py                    # Point d'entrée principal — boucle d'écoute
├── wake_android.py            # Script autonome pour réveiller un Android via TeamViewer
├── requirements.txt           # Dépendances Python
│
├── config/
│   ├── config.yaml.py         # Configuration (adresse MAC, microphone)
│   └── audio_settings.py      # Réglages audio (à compléter)
│
├── core/
│   ├── commands.py            # Écoute du micro et interprétation des commandes
│   ├── actions.py             # Actions exécutables (wake_pc, shutdown_pc)
│   └── security.py            # Couche sécurité (à compléter)
│
├── utils/
│   ├── logger.py              # Système de log horodaté
│   └── network.py             # Utilitaires réseau (à compléter)
│
└── tests/                     # Tests unitaires (à venir)
```

### Rôle de chaque module

| Module | Description |
|--------|-------------|
| `main.py` | Lance la boucle d'écoute infinie et gère l'arrêt manuel (Ctrl+C). |
| `core/commands.py` | Capte l'audio du micro, le convertit en texte et déclenche l'action correspondante. |
| `core/actions.py` | Contient les actions concrètes : envoi WoL, extinction PC. |
| `utils/logger.py` | Écrit chaque action dans le fichier `iot_commands.log`. |
| `config/config.yaml.py` | Contient l'adresse MAC du PC cible et l'index du microphone. |
| `wake_android.py` | Script indépendant ouvrant une session TeamViewer vers un appareil Android. |

---

## Prérequis

- **Python 3.8+** installé sur la machine.
- **Microphone fonctionnel** branché et reconnu par le système.
- **Connexion Internet** (requise pour l'API Google Speech).
- **Wake-on-LAN activé** dans le BIOS et la carte réseau du PC cible.
- **TeamViewer** installé (uniquement si vous utilisez `wake_android.py`).
- Sous Windows : les **droits administrateur** sont nécessaires pour exécuter `shutdown`.

---

## Installation

### 1. Cloner ou télécharger le projet

```bash
git clone <url-du-depot>
cd IoT_Assistant_Vocal
```

### 2. Créer un environnement virtuel (recommandé)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

> **Note** : sous Windows, l'installation de `pyaudio` peut échouer. Dans ce cas :
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```

### 4. Installer un client Wake-on-LAN système

Sous Linux/macOS :
```bash
sudo apt install wakeonlan      # Debian/Ubuntu
brew install wakeonlan          # macOS
```

Sous Windows, utilisez un binaire comme [WolCmd](https://www.depicus.com/wake-on-lan/wake-on-lan-cmd) accessible depuis le PATH.

---

## Configuration

### Fichier `config/config.yaml.py`

Renommez ce fichier en `config/config.yaml` (sans l'extension `.py`) puis adaptez les valeurs :

```yaml
mac_address: "AA:BB:CC:DD:EE:FF"   # Adresse MAC du PC à allumer
audio_device_index: 0              # Index du microphone à utiliser
```

Pour récupérer l'adresse MAC d'un PC :
- **Windows** : `ipconfig /all`
- **Linux** : `ip a` ou `ifconfig`

Pour récupérer l'index de votre microphone :

```python
import speech_recognition as sr
for i, name in enumerate(sr.Microphone.list_microphone_names()):
    print(i, name)
```

### Fichier `wake_android.py`

Modifiez la variable `teamviewer_id` pour qu'elle corresponde à l'identifiant TeamViewer de votre appareil Android :

```python
teamviewer_id = "381081405"   # ← Remplacer par VOTRE ID TeamViewer
```

---

## Utilisation

### Démarrer l'assistant vocal

Depuis la racine du projet :

```bash
python main.py
```

Vous verrez :

```
[+] Assistant vocal IoT démarré (Ctrl+C pour quitter)

[?] Parlez maintenant...
```

Prononcez clairement votre commande en français. Pour arrêter l'assistant : **Ctrl+C**.

### Réveiller un Android (script séparé)

```bash
python wake_android.py
```

---

## Commandes vocales disponibles

| Phrase à prononcer | Action exécutée |
|--------------------|-----------------|
| « **Allume** le PC » | Envoie un paquet Wake-on-LAN au PC distant. |
| « **Éteins** le PC » | Lance l'extinction immédiate du PC local. |

> Le système détecte les **mots-clés** (`allume`, `éteins`) dans la phrase complète. Vous pouvez donc dire indifféremment « *Allume mon ordinateur* » ou « *S'il te plaît, allume le PC* ».

---

## Journalisation (logs)

Toutes les actions sont enregistrées dans le fichier **`iot_commands.log`** à la racine du projet :

```
[2026-05-15 14:32:01] [NETWORK] Wake-on-LAN envoyé
[2026-05-15 14:35:12] [SYSTEM] Extinction PC
[2026-05-15 14:40:00] [SYSTEM] Arrêt manuel
```

Format : `[horodatage] [CATÉGORIE] description`

---

## Dépannage

| Problème | Cause probable | Solution |
|----------|----------------|----------|
| `pyaudio` ne s'installe pas | Manque de compilateur sous Windows | Utiliser `pipwin install pyaudio` |
| « Commande incomprise » | Audio peu clair / bruit ambiant | Rapprocher le micro, parler distinctement |
| Wake-on-LAN sans effet | WoL non activé dans le BIOS / carte réseau | Activer WoL et autoriser le réveil par paquet magique |
| `wakeonlan` introuvable | Binaire non installé/non dans le PATH | Installer un client WoL système |
| Erreur micro | Mauvais index audio | Ajuster `audio_device_index` dans `config.yaml` |

---

## Améliorations futures

- [ ] Compléter `core/security.py` : authentification vocale ou mot de passe vocal.
- [ ] Compléter `utils/network.py` : détection automatique de la MAC et ping.
- [ ] Ajouter un **mot d'activation** (hotword) type « Hey Assistant ».
- [ ] Support de la reconnaissance hors-ligne (Vosk, Whisper).
- [ ] Intégration de nouveaux appareils IoT (lampes, prises connectées).
- [ ] Tests unitaires dans le dossier `tests/`.
- [ ] Interface graphique ou notification système.

---

## Licence

Projet personnel à but éducatif. Libre d'utilisation et de modification.

## Auteur

Développé dans le cadre d'un projet IoT — PyCharm.
