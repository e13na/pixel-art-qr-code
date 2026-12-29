#PARTIE 1: PIXEL ART ALEATOIRE

from ipythonblocks import BlockGrid
from random import randint

#fonction qui renvoie un pixel art aléatoire
def art_alea():
    """
    fonction qui renvoie un pixel art aleatoire dans une grille 5x5 avec changement de couleur et position
    ________________________________________________________________________________________________
    @grille: grille 5x5 renvoyer par la fonction, contenant le pixel art
    @i: int

    """
#coeur de la fonction
    grille = BlockGrid(5, 5, block_size=50, fill=(220, 220, 220))
    for _ in range(randint(0, 25)):
        ligne_aleatoire = randint(0, 4) #x
        colonne_aleatoire = randint(0, 4) #y
        grille[ligne_aleatoire, colonne_aleatoire] = (randint(0, 255), randint(0, 255), randint(0, 255))

    return grille

#programme principal
art_alea()
