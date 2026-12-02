# Yboost-Foot – Qui va gagner la Coupe du monde 2030 ?

Projet Yboost B2 IA & Data (Ynov Toulouse). L'objectif est de prédire si une équipe nationale gagne un match, puis de simuler la Coupe du monde 2030 à partir de ces prédictions pour estimer les chances de chaque pays.

## Prérequis

- Python 3.10 ou plus récent

## Installation

```bash
git clone https://github.com/HaxTwoWater/Yboost-Foot.git
cd Yboost-Foot
python -m venv .venv
```

Activer l'environnement virtuel :

- Windows : `.venv\Scripts\activate`
- macOS / Linux : `source .venv/bin/activate`

Puis installer les dépendances :

```bash
pip install -r requirements.txt
```

## Récupérer les données

```bash
python src/download.py
```

Les fichiers sont téléchargés dans `data/raw/`. Les données ne sont pas versionnées (`data/` est dans le `.gitignore`) : chaque membre les récupère avec ce script.

## Les données

| | |
|---|---|
| Source | [international_results](https://github.com/martj42/international_results), par Mart Jürisoo |
| Contenu | Matchs internationaux masculins (hors JO et équipes B) |
| Période | 1872 à aujourd'hui, mis à jour régulièrement |

## Analyse exploratoire

Le notebook [`notebooks/analyse_foot.ipynb`](notebooks/analyse_foot.ipynb) explore les quatre fichiers du jeu de données avant toute modélisation.

### Lancer le notebook

Le notebook utilise aussi `matplotlib`, `seaborn` et Jupyter :

```bash
pip install matplotlib seaborn notebook
jupyter notebook notebooks/analyse_foot.ipynb
```

Le dossier où sont lus les CSV est défini par la variable `DATA` dans la première cellule. Adapte-la si tes fichiers sont ailleurs.

### Fichiers utilisés

| Fichier | Lignes | Contenu |
|---|---|---|
| `results.csv` | 49 945 | Un match par ligne : date, équipes, score, compétition, lieu, terrain neutre ou non |
| `goalscorers.csv` | 47 914 | Un but par ligne : buteur, minute, penalty, contre son camp |
| `shootouts.csv` | 700 | Séances de tirs au but : vainqueur, équipe qui tire en premier |
| `former_names.csv` | 36 | Anciens noms des sélections |

### Déroulé

1. **Chargement et qualité** : aucune valeur manquante ni doublon dans `results.csv`. Dans `goalscorers.csv`, le passeur est souvent absent (renseigné seulement pour les matchs récents) et on compte 79 doublons.
2. **Préparation** : ajout de colonnes dérivées (`year`, `decade`, `total_goals`, `goal_diff`, `outcome`, `winner`) et construction d'une table « longue » `team_matches` (une ligne par équipe et par match, avec buts pour/contre, résultat V/N/D et points 3/1/0). C'est cette table qui sert aux statistiques par équipe.
3. **Évolution dans le temps** : nombre de matchs par année, buts par match et nombre d'équipes actives par décennie.
4. **Avantage du terrain** : répartition des résultats à domicile et sur terrain neutre, et évolution par décennie.
5. **Compétitions** : compétitions les plus jouées et buts par match selon la compétition.
6. **Équipes** : bilan historique, puis classement plus juste limité aux matchs officiels depuis 2000.
7. **Scores** : fréquence des scores (heatmap) et plus larges victoires.
8. **Buteurs** : meilleurs buteurs, minute des buts, part des penalties et des CSC.
9. **Tirs au but** : réussite par équipe et avantage éventuel de tirer en premier.
10. **Zoom sur une équipe** : la France par défaut (variable `TEAM`), avec résultats par décennie, adversaires les plus fréquents et meilleurs buteurs. La fonction `face_a_face(team_a, team_b)` donne le bilan entre deux sélections.

### Résultats principaux

- **Volume** : de quelques matchs par an au XIXe siècle à plus de 1 000 aujourd'hui, avec des creux pendant les deux guerres mondiales et le COVID.
- **Buts** : la moyenne baisse de 4 à 5 buts par match avant 1950 à environ 2,7 depuis 1990.
- **Avantage du terrain** : l'équipe qui reçoit gagne 51 % de ses matchs, contre 26 % pour l'équipe qui se déplace. Sur terrain neutre, l'écart se réduit (44 % contre 33 %). Cet avantage est stable dans le temps.
- **Scores** : les plus fréquents sont 1-0, 1-1 et 0-0. Le record est Australie 31-0 Samoa américaines (2001).
- **Équipes** : le Brésil a le meilleur bilan historique (63 % de victoires, au moins 300 matchs). Depuis 2000, en matchs officiels, l'Espagne domine avec 2,33 points par match, devant l'Allemagne, l'Angleterre, les Pays-Bas et la France.
- **Buteurs** : 21,5 % des buts tombent entre la 76e et la 90e minute, contre 13 % dans le premier quart d'heure. Les penalties représentent 6,8 % des buts et les CSC 2 %.
- **Tirs au but** : l'équipe qui tire en premier gagne dans 52,4 % des 269 séances où l'ordre est connu, un avantage très faible.

### Limites

- Le détail des buteurs ne couvre que 31 % des matchs (surtout les grandes compétitions) : les totaux de buts par joueur sont inférieurs aux chiffres officiels.
- Le bilan historique des équipes ne tient pas compte du niveau des adversaires.
- `former_names.csv` est chargé mais pas encore utilisé pour regrouper les anciens noms d'un même pays.

### Pistes pour la suite

Ces observations orientent la prédiction des matchs : l'avantage du terrain et le niveau récent des équipes sont des variables à intégrer. Prochaines étapes envisagées : un classement Elo, un modèle de prédiction du résultat (régression logistique ou forêt aléatoire) et la prise en compte des anciens noms de pays.

## Structure du projet

```
Yboost-Foot/
├── app.py               # dashboard Streamlit (à venir)
├── requirements.txt     # dépendances Python
├── data/
│   ├── raw/             # fichiers téléchargés, non modifiés
│   └── processed/       # tableaux préparés
├── notebooks/
│   └── analyse_foot.ipynb  # analyse exploratoire des données
└── src/
    └── download.py      # téléchargement des données
```
