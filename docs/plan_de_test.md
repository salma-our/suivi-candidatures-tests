# Plan de test

**Périmètre :** application de suivi de candidatures (`app.py`), données fictives de `data_demo.csv` (5 candidatures).
**Environnement :** Windows 11, Python 3.11, Streamlit 1.51, Playwright (Chromium).
**Dernière exécution :** 13/12/2026, 5 tests automatisés réussis sur 3 exécutions consécutives.

## Cas de test

| Cas | US | Étapes | Résultat attendu | Type | Résultat obtenu |
|---|---|---|---|---|---|
| CT01 | US1 | 1. Ouvrir l'application | Compteurs "Envoyée" = 2 et "Refusée" = 1 | Automatisé | Conforme |
| CT02 | US2 | 1. Passer "Atlas Conseil" à "Envoyée"<br>2. Cliquer sur "Enregistrer"<br>3. Recharger la page | Message "Enregistré.", statut conservé, compteur "Envoyée" = 3 | Automatisé | Conforme |
| CT03 | US3 | 1. Cliquer sur la ligne vide<br>2. Saisir "Delta Conseil"<br>3. Cliquer sur "Enregistrer" | Statut par défaut "À envoyer", compteur "À envoyer" = 2, 6 candidatures enregistrées | Automatisé | Conforme |
| CT04 | US4 | 1. Passer "Atlas Conseil" à "Envoyée" | Compteur "Envoyée" = 3, "À envoyer" = 0 | Automatisé | Conforme |
| CT05 | US5 | 1. Ajouter une ligne sans entreprise<br>2. Cliquer sur "Enregistrer" | Ligne ni comptée ni enregistrée, 5 candidatures | Automatisé | Conforme au scénario, voir anomalie A01 |

## Anomalies

| N° | Cas | Description | Gravité | Correction proposée | Statut |
|---|---|---|---|---|---|
| A01 | CT05 | Une ligne sans nom d'entreprise est ignorée à l'enregistrement, mais l'application affiche "Enregistré." sans avertissement. L'utilisatrice peut croire que sa ligne est sauvegardée. | Moyenne | Afficher un message indiquant que les lignes sans entreprise ne sont pas enregistrées. | Ouverte |

## Limites des tests automatisés

- Le tableau de Streamlit est dessiné dans un canvas : les tests cliquent à une position fixe puis naviguent au clavier. Un changement de mise en page peut les faire échouer.
- Les tests s'exécutent sur Chromium uniquement.
- Non couverts : suppression d'une candidature, doublons, saisie dans "Poste" et "Notes".

## Diagramme BPMN
Parcours d'une candidature : [parcours_candidature.bpmn](parcours_candidature.bpmn), à ouvrir sur bpmn.io.
