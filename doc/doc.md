# Documentation
## Ajout sur votre script
### Importation
Pour que le programme fonction, il faut que le fichier _cynosura.py_ soit dans le même répertoire que votre jeu, ainsi que le dossier _data-save_.
Dans votre script il faut importer le fichier _cynosura.py_ soit:
```import cynosura```
### Initialisation
Au début de votre script, juste avant que le jeu ne démarre, il faut initialiser le systéme de sauvegarde soit:
```jeu=game()```
Ensuite, il faut ajouter un joueur:
```
j1=input('Nom du joueur n°1:')
jeu.add_player(j1)
```
Vous pouvez ajouter plusieurs joueur, il faut juste que chacun est un nom différent.
### Sauvegarde en fin de partie
Tout à la fin du script il faut sauvegarder vos données (nom et scores).
Pour cela, il faut d'abord les formater.
Ensuite, il faut créer une liste dans laquelle il y aura autant de tuple que de joueur, soit pour 2 joueurs:
```
scores = [(j1, scores_j1), (j2, scores_j2)]
```
Enfin, il faut les sauvegarder, soit:
```
jeu.on_quit(scores)
```
Voici tous ce dont vous avez besoin, la suite est pour aller plus loin.
## Guide des fonctions
### get_data()
Argument:
* filename, type=string, nom du fichier
Retourne le contenu du fichier sous forme de liste, chaque ligne de la liste est une ligne du fichier.
### set_data()
Arguments:
* filename, type=string, nom du fichier
* string, type=string, contenu à écrire
* mode, type=string, mode d'ouverture du fichier
Ecrit les données ```string``` dans le fichier.
### replace_data()
Arguments:
* filename, type=string, nom du fichier
* score, type=float, score du joueur
* name, type=string, nom du joueur
Remplace le score du joueur par le nouveau.
### convert() et rv_convert()
Arguments:
* filename, type=string, nom du fichier (pour convert())
* data, type=list, liste des données à convertir
Converti les données scores et noms d'un fichier en une liste (convert()), et inverse (rv_convert()).
### find_score()
Arguments:
* filename, type=string, nom du fichier
* name, type=string, nom du joueur dont on cherche le score
Retourne le score du joueur cherché et 0 si il n'existe pas encore.
### log_debug_add()
WIP
### csv_convert()
Argument:
* list_data, type=list, liste en entrée
Converti les données d'une liste float si possible et retourne la liste.
## Guide des class
### player()
#### __init__()
Argument:
* name, type=string, nom du joueur
Défini le nom, le score et l'existence du joueur dans la sauvegarde.
#### on_quit()
Argument:
* score_final, type=float, score obtenu lors de la partie
Sauvegarde les données du joueurs, son score additioner à celui dans la sauvegarde.
### game()
#### __init__()
Défini la liste des joueurs de la partie.
#### add_player()
Argument:
* name, type=string, nom du joueur
Ajoute le joueur à la liste des joueurs de la partie.
#### delete_player()
Argument:
* name, type=string, nom du joueur
Supprime le joueur à la liste des joueurs de la partie.
#### on_quit()
Argument:
* datas, type=list, liste des scores
Sauvegarde les scores de tout les joueurs de la partie