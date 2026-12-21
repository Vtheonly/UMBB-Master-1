import cv2
import numpy as np

# ==========================================
# EXERCICE 4 : Morphologie mathématique
# ==========================================

# 0) Chargement et binarisation de l'image de base
# Charger l'image 'Globules_rouges.jpg' en niveaux de gris[cite: 12]
im1 = cv2.imread('Images/Globules_rouges.jpg', cv2.IMREAD_GRAYSCALE)

if im1 is None:
    print("Erreur : Impossible de charger l'image. Vérifiez le chemin d'accès.")
else:
    # Binarisation de l'image pour obtenir une image binaire (imb1)[cite: 12]
    _, imb1 = cv2.threshold(im1, 127, 255, cv2.THRESH_BINARY)


# ==========================================
# FONCTIONS PERSONNELLES DE MORPHOLOGIE
# ==========================================

def mon_erosion(image, taille):
    """Érosion personnalisée : prend le minimum des pixels voisins."""
    h, w = image.shape
    pad = taille // 2
    # Remplissage des bords de l'image
    padded = np.pad(image, pad, mode='edge')
    resultat = np.zeros_like(image)

    for i in range(h):
        for j in range(w):
            voisinage = padded[i:i + taille, j:j + taille]
            resultat[i, j] = np.min(voisinage)
    return resultat


def ma_dilatation(image, taille):
    """Dilatation personnalisée : prend le maximum des pixels voisins."""
    h, w = image.shape
    pad = taille // 2
    padded = np.pad(image, pad, mode='edge')
    resultat = np.zeros_like(image)

    for i in range(h):
        for j in range(w):
            voisinage = padded[i:i + taille, j:j + taille]
            resultat[i, j] = np.max(voisinage)
    return resultat


def mon_ouverture(image, taille):
    """Ouverture personnalisée : Érosion suivie d'une Dilatation."""
    img_ero = mon_erosion(image, taille)
    return ma_dilatation(img_ero, taille)


def ma_fermeture(image, taille):
    """Fermeture personnalisée : Dilatation suivie d'une Érosion."""
    img_dil = ma_dilatation(image, taille)
    return mon_erosion(img_dil, taille)


# ==========================================
# 1) APPLICATION DES OPÉRATIONS MORPHOLOGIQUES
# ==========================================
# Application avec différentes tailles d'éléments structurants : 3x3, 5x5, 7x7[cite: 12]

tailles_kernels = [3, 5, 7]

for t in tailles_kernels:
    print(f"\n--- Traitement en cours avec un élément structurant de taille {t}x{t} ---")

    # Création du noyau (kernel) pour OpenCV
    kernel = np.ones((t, t), np.uint8)

    # ------------------------------------------
    # A) Utilisation des fonctions intégrées OpenCV[cite: 13]
    # ------------------------------------------
    erosion_cv = cv2.erode(imb1, kernel, iterations=1)
    dilation_cv = cv2.dilate(imb1, kernel, iterations=1)
    opening_cv = cv2.morphologyEx(imb1, cv2.MORPH_OPEN, kernel)
    closing_cv = cv2.morphologyEx(imb1, cv2.MORPH_CLOSE, kernel)

    # ------------------------------------------
    # B) Utilisation des fonctions personnelles développées ci-dessus
    # ------------------------------------------
    erosion_perso = mon_erosion(imb1, t)
    dilation_perso = ma_dilatation(imb1, t)
    opening_perso = mon_ouverture(imb1, t)
    closing_perso = ma_fermeture(imb1, t)

    # Affichage des résultats comparatifs (Exemple avec OpenCV)
    cv2.imshow('Image Binaire Originale', imb1)
    cv2.imshow(f'Erosion OpenCV ({t}x{t})', erosion_cv)
    cv2.imshow(f'Dilatation OpenCV ({t}x{t})', dilation_cv)
    cv2.imshow(f'Ouverture OpenCV ({t}x{t})', opening_cv)
    cv2.imshow(f'Fermeture OpenCV ({t}x{t})', closing_cv)

    # Appuyez sur une touche pour passer à la taille suivante du kernel
    cv2.waitKey(0)
    cv2.destroyAllWindows()