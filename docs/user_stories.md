# User stories

Données de départ (`data_demo.csv`) : 1 "À envoyer", 2 "Envoyée", 1 "Entretien passé", 0 "Offre", 1 "Refusée".

## US1 : voir où j'en suis
En tant que candidate, je veux voir le nombre de candidatures par statut, afin de savoir quoi relancer.

```gherkin
# language: fr
Fonctionnalité: Compteurs par statut
  Scénario: Afficher les compteurs au démarrage
    Étant donné une liste contenant 2 candidatures "Envoyée"
    Quand j'ouvre l'application
    Alors le compteur "Envoyée" affiche 2
```

## US2 : enregistrer mes modifications
En tant que candidate, je veux que mes modifications soient enregistrées, afin de les retrouver à la prochaine ouverture.

```gherkin
# language: fr
Fonctionnalité: Enregistrement
  Scénario: Retrouver une modification après rechargement
    Étant donné que j'ai changé le statut de "Atlas Conseil" en "Envoyée"
    Quand je clique sur "Enregistrer"
    Alors le message "Enregistré." s'affiche
    Et après rechargement de la page, le compteur "Envoyée" affiche 3
```

## US3 : ajouter une candidature
En tant que candidate, je veux ajouter une nouvelle candidature, afin de suivre toutes mes démarches au même endroit.

```gherkin
# language: fr
Fonctionnalité: Ajout d'une candidature
  Scénario: Ajouter une candidature avec le statut par défaut
    Étant donné que le compteur "À envoyer" affiche 1
    Quand j'ajoute une ligne avec l'entreprise "Delta Conseil"
    Alors le statut proposé est "À envoyer"
    Et le compteur "À envoyer" affiche 2
    Et après enregistrement, "Delta Conseil" figure dans les données
```

## US4 : changer un statut
En tant que candidate, je veux changer le statut d'une candidature, afin de connaître son état.

```gherkin
# language: fr
Fonctionnalité: Changement de statut
  Scénario: Passer une candidature à "Envoyée"
    Étant donné que "Atlas Conseil" a le statut "À envoyer"
    Et que le compteur "Envoyée" affiche 2
    Quand je choisis le statut "Envoyée" pour "Atlas Conseil"
    Alors le compteur "Envoyée" affiche 3
    Et le compteur "À envoyer" affiche 0
```

## US5 : entreprise obligatoire
En tant que candidate, je veux que le nom de l'entreprise soit obligatoire, afin d'éviter les candidatures impossibles à identifier.

```gherkin
# language: fr
Fonctionnalité: Nom d'entreprise obligatoire
  Scénario: Ajouter une ligne sans nom d'entreprise
    Étant donné que le compteur "À envoyer" affiche 1
    Quand j'ajoute une ligne sans saisir d'entreprise
    Et que je clique sur "Enregistrer"
    Alors le compteur "À envoyer" affiche 1
    Et les données contiennent toujours 5 candidatures
```
