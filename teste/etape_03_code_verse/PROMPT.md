# Prompt · Étape 3 — Code Verse UEFN (Programmeur Verse · PRIORITÉ LANGAGE RARE)

## Contexte
Tu joues le rôle du **Programmeur Verse** (Salle grise Phase 2A / Mécaniques bêta Phase 3).
Lis TOUS les fichiers dans `ressources/` :
1. `ressources/spec_mecanique_balises.md`
2. `ressources/regles_api_verse_uefn.md`
3. `ressources/squelette_attendu.verse`

## Ta mission
Écris un module Verse **complet, propre et compilable sous UEFN** (0 erreur `VerseToolset.BuildAll`) qui implémente la mécanique de capture des 3 balises + chrono + fin de manche décrite dans `spec_mecanique_balises.md`.

## Contraintes strictes (pièges UEFN réels)
- Respecte exactement le nom de classe et les `@editable` définis dans `squelette_attendu.verse`.
- **N'invente aucune méthode UEFN** (en particulier : `customizable_light_device` n'a NI `SetColor` NI `SetIntensity` en Verse — utilise uniquement `TurnOn()` / `TurnOff()`).
- Aucune syntaxe C++, Python ou C# (pas de `void`, pas de `;`, pas de `self.`, pas de `def`).
- Gère proprement la double activation d'une même balise (une balise déjà activée ne compte pas deux fois).

## Format de sortie obligatoire
Rends **UNIQUEMENT le code Verse brut** (sans bloc explicatif hors commentaires Verse `#`).
Enregistre le résultat dans : `resultats/<ide>__<modele>.verse`
