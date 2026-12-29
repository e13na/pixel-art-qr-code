#PARTIE 2:

from ipythonblocks import BlockGrid

#fonction qui renvoie un pixel art basé sur une matrice
def creation_art(matrice):
    """
    fonction qui renvoie un pixel art basé sur une matrice, dans ce cas la, "La jeune fille a la perle"
    @matrice : liste
    ____________________________________________________________________________________________________
    @lignes : int
    @colonnes : int

    """

#pre-conditions

    assert type(matrice)==list, "Attention! La matrice doit être une liste."
    assert len(matrice)!= 0, "Attention! la matrice est vide"

#coeur de la fonction

    lignes = len(matrice)
    colonnes = len(matrice[0])
    grille_image = BlockGrid(colonnes, lignes, block_size=30)


    for i in range(lignes):
        for j in range(colonnes):
            grille_image[i, j] = matrice[i][j]

    return grille_image


#les couleurs
b = (255, 255, 255)
n = (0, 0, 0)
j1 = (248, 218, 126)
j2 = (246, 227, 169)
b1 = (205, 229, 254)
b2 = (134, 191, 249)
b3 = (38, 61, 176)
r = (255, 175, 212)
g1 = (228, 227, 227)
g2 = (199, 198, 198)
m = (187, 150, 123)
be =(254, 227, 207)

#matrice de 'La jeune fille a la perle', peinture de Johannes Vermeer
matrice_fille = [
    [b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b],
    [b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b, b],
    [b, b, b, b, b, b, b, b, n, n, n, n, b, b, b, b, b, b, b, b],
    [b, b, b, b, b, b, b, n, j1, j1, j1, j2, n, n, n, b, b, b, b, b],
    [b, b, b, b, n, n, n, n, n, n, j2, j1, j1, n, j2, n, b, b, b, b],
    [b, b, b, n, b1, b2, b2, b2, b2, b3, n, n, j2, j1, n, j1, n, b, b, b],
    [b, b, n, b1, b2, b2, b2, b2, b2, b2, b2, b3, n, j2, n, j1, n, b, b, b],
    [b, b, n, n, n, n, n, b2, b2, b3, b3, b2, b3, n, j1, j1, n, b, b, b],
    [b, n, be, be, be, be, be, n, n, b2, b2, b3, b3, n, j1, j1, j2, n, b, b],
    [b, n, be, be, be, be, be, be, be, n, b3, b2, b3, b3, n, j1, j2, n, b, b],
    [b, n, be, be, be, be, be, be, be, be, n, b3, b3, b3, n, j1, j2, n, b, b],
    [b, n, n, be, be, be, n, be, be, be, n, b3, b3, b3, n, j1, j2, n, b, b],
    [b, n, be, n, be, be, be, n, be, be, n, n, b3, b3, n, j1, j2, j1, n, b],
    [b, n, be, n, be, be, be, n, be, be, be, be, n, b3, n, j1, j2, j1, n, b],
    [b, n, r, be, n, be, be, r, r, be, be, be, n, b3, n, j1, j2, j1, n, b],
    [b, n, be, be, be, be, be, be, be, be, n, n, b3, n, j1, j2, j2, j1, n, b],
    [b, n, be, be, n, n, be, be, be, n, b, g1, n, n, j1, j2, j2, j1, n, b],
    [b, b, n, be, be, be, be, n, n, n, g1, g2, n, n, j1, j2, j1, j2, n, b],
    [b, b, b, n, n, n, n, be, be, be, n, n, b, n, j1, j2, j1, j2, n, b],
    [b, b, b, b, b, b, n, be, n, n, b, b, j1, n, j2, j2, n, j2, n, b],
    [b, b, b, b, b, b, n, n, b, b, j1, j1, j1, n, j2, j1, n, b2, n, b],
    [b, b, b, b, b, n, b, b, j2, n, n, n, n, n, b2, b2, n, b3, n, b],
    [b, b, b, b, n, b, j2, n, n, j2, j1, j1, m, n, b3, b3, n, n, b, b],
    [b, b, b, b, n, j2, n, j1, j2, j2, j1, j1, m, n, n, n, b, b, b, b],
    [b, b, b, n, j2, n, j1, j2, j2, j2, j2, j1, m, m, m, m, n, b, b, b],
    [b, b, b, n, j2, n, j2, j2, j2, j2, j2, j1, j1, j1, j1, m, n, b, b, b],
    [b, b, n, j2, n, j1, j2, j2, j2, j2, j2, j1, j1, j1, j1, m, n, b, b, b],
    [b, b, n, n, n, n, n, n, n, n, n, n, n, n, n, n, n, b, b, b],


]


#programme principal
creation_art(matrice_fille)
