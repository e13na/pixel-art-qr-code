#PARTIE 3:

from ipythonblocks import BlockGrid

#dictionnaire des valeurs du code ASCII des lettres de l'alphabet
Lettres = {
    'A': 65, 'B': 66, 'C': 67, 'D': 68, 'E': 69, 'F': 70, 'G': 71, 'H': 72, 'I': 73, 'J': 74, 'K': 75, 'L': 76, 'M': 77,
    'N': 78, 'O': 79, 'P': 80, 'Q': 81, 'R': 82, 'S': 83, 'T': 84, 'U': 85, 'V': 86, 'W': 87, 'X': 88, 'Y': 89, 'Z': 90
}



#fonction qui converti un nombre en binaire
def binaire(nb):
    '''
    fonction qui converti un nombre en binaire
    @nb : int
    ________________________________________
    @resultat : str
    '''

#coeur de la fonction
    resultat = ""
    while nb > 0:
        resultat = str(nb % 2) + resultat
        nb //= 2
    while len(resultat) < 8:
        resultat = '0' + resultat
    return resultat


#jeu d'autotest
assert binaire(25)=='00011001'
assert binaire(40)=='00101000'
assert binaire(12)=='00001100'




#fonction qui converti un nom en binaire sous forme de liste
def nom_Bin(Nom):
    '''
    fonction qui converti un nom en binaire sous forme de liste
    @Nom : str
    __________________________________________________
    @nom_bin : list
    '''

#pre-condition
    assert len(Nom)<=8, "Attention!, le nom ne peut pas depacer 8 lettres."

#coeur de la fonction
    nom_bin = []
    for lettre in Nom:
        bini = binaire(Lettres[lettre])
        nom_bin.append(bini)
    return nom_bin

#jeu d'autotest
assert nom_Bin('ELENA')==['01000101', '01001100', '01000101', '01001110', '01000001']
assert nom_Bin('PETER')==['01010000', '01000101', '01010100', '01000101', '01010010']
assert nom_Bin('NSI')==['01001110', '01010011', '01001001']



#fonction qui cree un qr-code a partir du nom en binaire
def QR_code(Nom):
    """
    fonction qui cree un qr-code a partir du nom en binaire
    @Nom : str
    __________________________________________________
    @Longueur: int
    @Nom: str
    @i: int
    @j: int
    """
#pre-conditions
    assert type(Nom) == str


#coeur de la fonction
    longueur = len(Nom)
    grille = BlockGrid(8, longueur, block_size=40, fill=(220, 220, 220))
    rep_binaire = nom_Bin(Nom)

    for i in range(longueur):
        for j in range(8):
            if rep_binaire[i][j] == '1':
                grille[i, j] = (255, 255, 255)
            else:
                grille[i, j] = (0, 0, 0)

    return grille

# Programme Principal
QR_code("ELENA")
