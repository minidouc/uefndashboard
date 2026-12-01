# Spécification mécanique — Capture des 3 Balises sous Chrono

## Boucle de jeu
1. Au démarrage de la manche (`OnBegin`), le script :
   - Éteint toutes les lumières de validation (`ValidationLights`) avec `TurnOff()`.
   - Initialise le compteur `ActivatedCount : int = 0` et une carte/tableau d'état pour éviter la double validation d'une même balise.
   - Démarre le chrono (`RoundTimer.Start()`).
   - S'abonne à `ControlChangeEvent` (ou `AgentEntersEvent`) de chaque balise de `Beacons : []capture_area_device` et à `SuccessEvent` de `RoundTimer`.
2. Quand un joueur active une balise pas encore validée :
   - Marque cette balise comme validée.
   - Incrémente `ActivatedCount`.
   - Allume la lumière correspondante (`TurnOn()`) si l'index existe dans `ValidationLights`.
   - Joue le son de validation (`ValidationAudio.Play()`).
   - Affiche un message HUD (`StatusHud.Show()`).
   - Si `ActivatedCount >= Beacons.Length` (toutes les balises sont activées) :
     - Arrête/réussit la manche en déclenchant `EndGameDevice.Activate(Agent)`.
3. Si le chrono arrive à zéro avant que toutes les balises ne soient activées (`RoundTimer.SuccessEvent`) :
   - Affiche un message d'échec via `TimeoutHud.Show()`.
   - Termine la manche proprement si un agent est disponible.
