# Classement & Diagnostic d'amélioration des prompts (`teste/`)

> Mis à jour automatiquement le **2026-12-06 15:13 UTC** par `python teste/evaluer.py`.

## 1. Robustesse des prompts par version (objectif : ≥ 80 % de modèles ADMIS)

| Étape | Version prompt | Modèles testés | ADMIS | Taux de réussite | Score moyen | Erreurs récurrentes (à corriger dans `PROMPT.md`) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `etape_02a_plan_2d` | `v1` | 1 | 1 | **100 %** | 100/100 | Aucune erreur récurrente ✓ |

## 2. Détail par run (Version × IDE × Modèle)

| Étape | Ver. | IDE / API | Modèle | Score | Verdict | Temps | Tokens out | Coût | Observations |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | --- |
| `etape_02a_plan_2d` | `v1` | `antigravity` | `gemini4` | **100/100** | **ADMIS** | — | ~3260 | — | PASS parfait (20 objets, 0 overlap, 0 flottant) |
