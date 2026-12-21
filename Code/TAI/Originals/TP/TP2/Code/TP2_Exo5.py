import cv2
import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# TP : EXPANSION ET EGALISATION DES HISTOGRAMMES
# ============================================================

# 0) Chargement des images de base

# Charger l'image 'compteur.jpg' en niveaux de gris
img1 = cv2.imread('Images/compteur.jpg', cv2.IMREAD_GRAYSCALE)

# Charger l'image couleur 'glaucome-haut-gauche.jpg'
imc1 = cv2.imread('Images/glaucome-haut-gauche.jpg', cv2.IMREAD_COLOR)

# Verifier que les deux images sont bien chargees
if img1 is None:
    raise FileNotFoundError("Impossible de charger Images/compteur.jpg")

if imc1 is None:
    raise FileNotFoundError("Impossible de charger Images/glaucome-haut-gauche.jpg")


# ============================================================
# 1) EXPANSION DYNAMIQUE DE L'HISTOGRAMME
# ============================================================

# -------------------- A. Methode personnelle --------------------

# Rechercher l'intensite minimale et maximale de l'image
min_img = np.min(img1)
max_img = np.max(img1)

# Eviter la division par zero
if max_img != min_img:
    # Appliquer la formule de l'expansion dynamique
    img_exp_perso = ((img1.astype(float) - min_img) * 255 /
                     (max_img - min_img))

    # Convertir le resultat en entiers entre 0 et 255
    img_exp_perso = np.uint8(np.clip(img_exp_perso, 0, 255))
else:
    img_exp_perso = img1.copy()


# -------------------- B. Methode avec OpenCV --------------------

# Etaler les intensites de l'image entre 0 et 255
img_exp_cv = cv2.normalize(img1, None, 0, 255, cv2.NORM_MINMAX)


# ============================================================
# 2) EGALISATION GLOBALE DE L'HISTOGRAMME
# ============================================================

# -------------------- A. Methode personnelle --------------------

# Calculer l'histogramme de l'image (256 niveaux de gris)
hist = cv2.calcHist([img1], [0], None, [256], [0, 256])

# Convertir l'histogramme en tableau d'entiers
hist = hist.flatten()

# Calculer l'histogramme cumule
hist_cumule = np.cumsum(hist)

# Calculer le nombre total de pixels
N = img1.size

# Construire la table de transformation des niveaux de gris
# Formule du TP : nouvelle valeur = 255 * HC(intensite) / N
table = np.round(255 * hist_cumule / N).astype(np.uint8)

# Appliquer la table a chaque pixel de l'image
img_egal_perso = table[img1]


# -------------------- B. Methode avec OpenCV --------------------

# Appliquer l'egalisation globale avec la fonction equalizeHist
img_egal_cv = cv2.equalizeHist(img1)


# ============================================================
# 3) EGALISATION ADAPTATIVE AHE
# ============================================================

# AHE : Adaptive Histogram Equalization
# Le principe consiste a egaliser l'histogramme local autour de chaque pixel.
# OpenCV ne propose pas de fonction AHE distincte dans son API standard.
# Nous realisons donc ici une version personnelle simple.

# Choisir la taille du voisinage (elle doit etre impaire)
taille = 15
rayon = taille // 2

# Ajouter une bordure pour traiter les pixels situes sur les bords
img_bord = cv2.copyMakeBorder(
    img1, rayon, rayon, rayon, rayon, cv2.BORDER_REFLECT
)

# Creer une image resultat initialisee a zero
img_ahe_perso = np.zeros_like(img1)

# Parcourir tous les pixels de l'image
for i in range(img1.shape[0]):
    for j in range(img1.shape[1]):

        # Extraire le voisinage autour du pixel courant
        voisinage = img_bord[i:i + taille, j:j + taille]

        # Calculer l'histogramme local du voisinage
        hist_local = np.bincount(voisinage.flatten(), minlength=256)

        # Calculer l'histogramme cumule local
        hist_cumule_local = np.cumsum(hist_local)

        # Lire l'intensite du pixel central
        intensite = img1[i, j]

        # Calculer la nouvelle intensite du pixel central
        nouvelle_intensite = round(
            255 * hist_cumule_local[intensite] / voisinage.size
        )

        # Affecter la nouvelle intensite au pixel resultat
        img_ahe_perso[i, j] = np.clip(nouvelle_intensite, 0, 255)


# ============================================================
# 4) EGALISATION ADAPTATIVE CLAHE
# ============================================================

# CLAHE : Contrast Limited Adaptive Histogram Equalization
# Le principe :
# - diviser l'image en petites zones ;
# - limiter les pics de l'histogramme de chaque zone ;
# - redistribuer les effectifs excedentaires ;
# - egaliser chaque zone.

# -------------------- A. Methode avec OpenCV --------------------

# Creer l'objet CLAHE
# clipLimit : limite du contraste
# tileGridSize : nombre de zones (colonnes, lignes)
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))

# Appliquer CLAHE sur l'image en niveaux de gris
img_clahe_cv = clahe.apply(img1)


# -------------------- B. Methode personnelle simplifiee --------------------

# Nombre de zones dans l'image
nb_lignes = 8
nb_colonnes = 8

# Initialiser l'image resultat
img_clahe_perso = np.zeros_like(img1)

# Diviser les indices de l'image en petites zones
lignes = np.array_split(np.arange(img1.shape[0]), nb_lignes)
colonnes = np.array_split(np.arange(img1.shape[1]), nb_colonnes)

# Parcourir les zones de l'image
for lignes_zone in lignes:
    for colonnes_zone in colonnes:

        # Extraire la zone courante
        zone = img1[
            lignes_zone[0]:lignes_zone[-1] + 1,
            colonnes_zone[0]:colonnes_zone[-1] + 1
        ]

        # Calculer le nombre de pixels de la zone
        nombre_pixels = zone.size

        # Calculer l'histogramme de la zone
        hist_zone = np.bincount(zone.flatten(), minlength=256)

        # Fixer un seuil de limitation de l'histogramme
        seuil = max(1, int(2.0 * nombre_pixels / 256))

        # Limiter les valeurs de l'histogramme qui depassent le seuil
        excedent = np.maximum(hist_zone - seuil, 0).sum()
        hist_zone = np.minimum(hist_zone, seuil)

        # Redistribuer l'excedent entre les 256 niveaux de gris
        quotient = int(excedent) // 256
        reste = int(excedent) % 256
        hist_zone = hist_zone + quotient
        hist_zone[:reste] += 1

        # Calculer l'histogramme cumule de la zone
        hist_cumule_zone = np.cumsum(hist_zone)

        # Construire la table de transformation de la zone
        table_zone = np.round(
            255 * hist_cumule_zone / nombre_pixels
        )
        table_zone = np.clip(table_zone, 0, 255).astype(np.uint8)

        # Appliquer la transformation aux pixels de la zone
        img_clahe_perso[
            lignes_zone[0]:lignes_zone[-1] + 1,
            colonnes_zone[0]:colonnes_zone[-1] + 1
        ] = table_zone[zone]


# ============================================================
# 5) AFFICHAGE DES RESULTATS POUR L'IMAGE EN NIVEAUX DE GRIS
# ============================================================

plt.figure(figsize=(14, 9))

plt.subplot(2, 4, 1)
plt.imshow(img1, cmap='gray')
plt.title('Image originale')
plt.axis('off')

plt.subplot(2, 4, 2)
plt.imshow(img_exp_perso, cmap='gray')
plt.title('Expansion personnelle')
plt.axis('off')

plt.subplot(2, 4, 3)
plt.imshow(img_exp_cv, cmap='gray')
plt.title('Expansion OpenCV')
plt.axis('off')

plt.subplot(2, 4, 4)
plt.imshow(img_egal_perso, cmap='gray')
plt.title('Egalisation personnelle')
plt.axis('off')

plt.subplot(2, 4, 5)
plt.imshow(img_egal_cv, cmap='gray')
plt.title('Egalisation OpenCV')
plt.axis('off')

plt.subplot(2, 4, 6)
plt.imshow(img_ahe_perso, cmap='gray')
plt.title('AHE personnelle')
plt.axis('off')

plt.subplot(2, 4, 7)
plt.imshow(img_clahe_perso, cmap='gray')
plt.title('CLAHE personnelle')
plt.axis('off')

plt.subplot(2, 4, 8)
plt.imshow(img_clahe_cv, cmap='gray')
plt.title('CLAHE OpenCV')
plt.axis('off')

plt.tight_layout()
plt.show()


# ============================================================
# 6) TRAITEMENT DE L'IMAGE COULEUR
# ============================================================

# Pour une image couleur, on ne traite pas separement les canaux B, G et R.
# On passe dans l'espace YCrCb et on applique le traitement sur Y seulement.

# Convertir l'image couleur BGR vers YCrCb
imc_ycrcb = cv2.cvtColor(imc1, cv2.COLOR_BGR2YCrCb)

# Separer les composantes Y, Cr et Cb
Y, Cr, Cb = cv2.split(imc_ycrcb)

# Appliquer l'egalisation globale sur la luminance Y
Y_egal = cv2.equalizeHist(Y)

# Recomposer l'image avec Y modifie et Cr, Cb inchanges
imc_ycrcb_egal = cv2.merge((Y_egal, Cr, Cb))

# Reconvertir l'image YCrCb vers BGR
imc_egal = cv2.cvtColor(imc_ycrcb_egal, cv2.COLOR_YCrCb2BGR)

# Afficher l'image couleur originale et son resultat
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(imc1, cv2.COLOR_BGR2RGB))
plt.title('Image couleur originale')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(cv2.cvtColor(imc_egal, cv2.COLOR_BGR2RGB))
plt.title('Egalisation de la luminance Y')
plt.axis('off')

plt.tight_layout()
plt.show()


# ============================================================
# 7) AFFICHAGE DE L'HISTOGRAMME AVANT ET APRES EGALISATION
# ============================================================

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.hist(img1.ravel(), bins=256, range=[0, 256])
plt.title('Histogramme original')
plt.xlabel('Niveau de gris')
plt.ylabel('Nombre de pixels')

plt.subplot(1, 2, 2)
plt.hist(img_egal_perso.ravel(), bins=256, range=[0, 256])
plt.title('Histogramme apres egalisation')
plt.xlabel('Niveau de gris')
plt.ylabel('Nombre de pixels')

plt.tight_layout()
plt.show()


# ============================================================
# 8) ENREGISTREMENT DES RESULTATS
# ============================================================

cv2.imwrite('Images/resultat_expansion_personnelle.jpg', img_exp_perso)
cv2.imwrite('Images/resultat_expansion_opencv.jpg', img_exp_cv)
cv2.imwrite('Images/resultat_egalisation_personnelle.jpg', img_egal_perso)
cv2.imwrite('Images/resultat_egalisation_opencv.jpg', img_egal_cv)
cv2.imwrite('Images/resultat_ahe_personnelle.jpg', img_ahe_perso)
cv2.imwrite('Images/resultat_clahe_personnelle.jpg', img_clahe_perso)
cv2.imwrite('Images/resultat_clahe_opencv.jpg', img_clahe_cv)
cv2.imwrite('Images/resultat_couleur_egalisee.jpg', imc_egal)


