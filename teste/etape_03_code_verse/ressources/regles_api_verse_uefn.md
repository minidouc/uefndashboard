# Référence rapide des vraies API Verse UEFN (et pièges connus)

## Imports valides
```verse
using { /Fortnite.com/Devices }
using { /Verse.org/Simulation }
using { /UnrealEngine.com/Temporary/Diagnostics }
```

## Méthodes vérifiées sur les appareils utilisés
- `capture_area_device` :
  - `AgentEntersEvent` (écoute un `agent`)
  - `ControlChangeEvent` (écoute un `agent`)
- `customizable_light_device` :
  - `TurnOn()`
  - `TurnOff()`
  - **PIÈGE CONNU :** `customizable_light_device` n'a **PAS** `SetColor`, **PAS** `SetIntensity`, **PAS** `SetLightColor` en Verse ! (Erreur vErr 3506 prouvée sur corpo-plaza).
- `timer_device` :
  - `Start()`
  - `SuccessEvent` (reçoit `?agent`)
- `audio_player_device` :
  - `Play()`
- `hud_message_device` :
  - `Show()` ou `Show(Agent)`
- `end_game_device` :
  - `Activate(Agent)`

## Rappel syntaxe Verse
- Classe : `beacon_round_manager := class(creative_device):`
- Point d'entrée : `OnBegin<override>()<suspends>:void=`
- Variable mutable : `var ActivatedCount : int = 0`
- Tableau indexé faillible : `if (Light := ValidationLights[Index]):`
- Pour passer un index dans un abonnement d'événement : utiliser une petite classe handler dédiée (ex. `beacon_handler := class:`) plutôt qu'une lambda non supportée.
