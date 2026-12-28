# AirPlay-Windows

Récepteur AirPlay gratuit (GPLv3) pour Windows — transformez un PC Windows en récepteur AirPlay pour que votre iPhone, iPad ou Mac puisse y refléter son écran ou y diffuser de l'audio.

**[English version](./README.md)**

## Installation

1. Téléchargez la dernière version depuis la [page Releases](https://github.com/Thomas-lab17/AirPlay-Windows/releases/latest).
2. Choisissez le paquet **x64** (quasi tous les PC) — prenez **arm64** uniquement sur un PC Windows sur ARM.
3. Deux formats possibles :
   - **MSI** (`AirPlay-Windows-x64.msi`) : installe l'application et crée les raccourcis (recommandé).
   - **ZIP portable** (`AirPlay-Windows-x64-portable.zip`) : décompressez où vous voulez et lancez `AirPlay-Windows.exe` — aucune installation.

> **Note Windows Defender / SmartScreen** : l'exécutable n'est pas signé, Windows affichera un avertissement.
> Cliquez sur **Plus d'infos** puis **Exécuter quand même**. Si vous ne faites pas confiance, compilez-le vous-même
> (voir [Compiler depuis les sources](#compiler-depuis-les-sources)).
>
> Au premier lancement, **autorisez le pare-feu Windows** lorsque Windows le demande, sinon l'application ne sera pas découvrable.

## Première utilisation

Au premier lancement, AirPlay-Windows vérifie si le **service Bonjour** d'Apple (mDNS) est installé sur le PC :

- S'il est absent, une fenêtre vous propose de l'installer — c'est **recommandé** pour une découverte fiable.
  Acceptez et suivez la demande UAC (droits administrateur) : l'application se redémarre toute seule.
- Vous pouvez refuser : l'application fonctionne quand même, mais ces conditions doivent alors être réunies :
  1. Les deux appareils sur le **même réseau local**.
  2. Le **Bluetooth activé** sur les deux appareils.
  3. L'option **Enable Bluetooth Discovery** cochée dans l'application (cochée par défaut).

  Sans Bonjour, vos appareils risquent de ne pas se trouver.

## Utiliser AirPlay-Windows

### Depuis le PC (icône dans la barre des tâches)

- **Démarrer / arrêter** le serveur AirPlay : clic droit sur l'icône AirPlay-Windows dans la zone de notification → *Start* / *Stop*.
- **Lancer au démarrage de Windows** : cochez **Open AirPlay-Windows at login** dans la fenêtre de l'application.
- Le serveur doit être **en cours d'exécution** (statut *UxPlay server running*) pour recevoir une connexion.

### Depuis votre iPhone / iPad

1. Assurez-vous que le PC et l'appareil sont sur le **même réseau Wi-Fi** et que le serveur tourne.
2. Ouvrez le **Centre de contrôle** (balayez depuis le coin supérieur droit de l'écran).
3. Touchez **Recopie d'écran** (icône deux rectangles).
4. Sélectionnez **AirPlay-Windows** dans la liste (c'est le nom diffusé par défaut — modifiable, voir [Configuration](#configuration)).
5. Votre écran s'affiche sur le PC. Pour arrêter : Centre de contrôle → Recopie d'écran → *Arrêter la recopie*.

> Le nom que voit votre iPhone est configurable : `-n VotreNom` (voir Configuration) — pratique si le PC doit apparaître
> sous un autre nom ou si plusieurs récepteurs existent sur le réseau.

### Depuis un Mac

Centre de contrôle → **Miroir d'écran** (ou l'icône AirPlay dans la barre de menu) → sélectionnez **AirPlay-Windows**.

### Diffusion audio uniquement

Depuis l'iPhone/iPad/Mac : appuyez sur l'icône AirPlay dans Musique ou une autre app audio, puis choisissez **AirPlay-Windows** comme sortie.

## Configuration

Les arguments du moteur UxPlay sont lus depuis un fichier `arguments.txt`. Ordre de priorité :

1. `%ProgramData%\AirPlay-Windows\arguments.txt` (machine — prioritaire si présent)
2. `%APPDATA%\Thomas-lab17\AirPlay-Windows\arguments.txt` (utilisateur)
3. Valeur par défaut intégrée : `-n AirPlay-Windows -nh`

Les variables d'environnement sont développées au démarrage. Exemple :

```text
-n %COMPUTERNAME% -nh
```

Après modification de `arguments.txt`, **redémarrez l'application** pour appliquer les changements.

Par défaut (`-scrsv 1`), AirPlay-Windows empêche la mise en veille de l'écran et du PC
pendant la recopie d'écran et la lecture audio, y compris en mode Audio Only.
À la fin de la lecture, les délais de veille habituels s'appliquent à nouveau.
Utilisez `-scrsv 0` pour laisser Windows gérer la veille ou `-scrsv 2` pour empêcher
la mise en veille même en attente de connexion.

### Découverte alternative : balise Bluetooth LE

AirPlay-Windows embarque une balise Bluetooth LE comme voie de découverte alternative quand le mDNS (Bonjour) ne trouve pas le PC. Cochez **Enable Bluetooth Discovery** (activé par défaut) : le serveur s'annonce alors en Bluetooth LE et reste découvrable par votre iPhone/iPad/Mac.

## Problèmes connus

- Parfois, juste après la connexion de l'iPhone, le flux apparaît **figé**. Une seconde connexion règle le problème.
  Il s'agit probablement d'un bug amont (UxPlay), peut-être déjà corrigé dans une version plus récente.
- Risque de latence après certaines mises à jour iOS ; si vous le constatez, vérifiez qu'une version plus récente est disponible.

## Dépannage rapide

| Symptôme | Solution |
|---|---|
| L'appareil ne trouve pas le PC | Même réseau Wi-Fi (pas d'isolation client/AP) ; serveur démarré ; pare-feu : autoriser AirPlay-Windows ; Bonjour Service installé |
| Aucun son / image de mauvaise qualité | Vérifiez le réseau ; essayez de reconnecter |
| SmartScreen bloque l'installation | Plus d'infos → Exécuter quand même (binaire non signé) |

## Compiler depuis les sources

Voir [BUILDING.md](./docs/BUILDING.md) (en anglais).

## Crédits

AirPlay-Windows est un fork de [leapbtw/uxplay-windows](https://github.com/leapbtw/uxplay-windows).
Le moteur AirPlay est [UxPlay](https://github.com/FDH2/UxPlay) (GPLv3).

AirPlay-Windows n'est ni affilié ni approuvé par Apple Inc. AirPlay est une marque d'Apple Inc.

## Licence

GPLv3 — voir [LICENSE](./docs/LICENSE.rtf).
