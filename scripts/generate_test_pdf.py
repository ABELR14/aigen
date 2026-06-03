from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import os

def create_pdf(path, text_content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    c = canvas.Canvas(path, pagesize=A4)
    textobject = c.beginText()
    textobject.setTextOrigin(50, 800)
    textobject.setFont("Helvetica", 10)
    
    # Gérer les sauts de ligne basiques pour ReportLab
    lines = text_content.split('\n')
    for line in lines:
        textobject.textLine(line)
        
    c.drawText(textobject)
    c.save()

content = """Manuel de Maintenance - Pompe Centrifuge Modèle PCX-150

Page 1 – Page de garde
MANUEL DE MAINTENANCE ET D'UTILISATION
Pompe Centrifuge Modèle PCX-150
Version 2.1 – Mars 2025
Société Industrielle Exemple – Maintenance Prédictive

Page 2 – Table des matières
Description générale ...................................................... 3
Caractéristiques techniques .......................................... 3
Procédures de maintenance préventive .......................... 4
3.1 Vidange et remplacement de l'huile de roulement .... 4
3.2 Inspection des joints mécaniques ............................ 5
3.3 Contrôle de l'alignement et des vibrations .............. 5
3.4 Nettoyage du filtre d'aspiration ............................... 6
Procédures détaillées .................................................... 6
4.1 Procédure de vidange huile roulements ................... 6
4.2 Remplacement garniture mécanique ....................... 7
Fréquences recommandées ........................................... 8
Signes d'alerte et dépannage ........................................ 9

Page 3 – Description et caractéristiques
La pompe centrifuge PCX-150 est conçue pour le transfert de liquides propres ou légèrement chargés.
Débit nominal : 150 m³/h
Hauteur manométrique : 45 m
Puissance moteur : 22 kW – 400 V triphasé
Vitesse de rotation : 1450 tr/min
Matériaux : Corps en fonte – Impeller en inox 316
Garniture : Joint mécanique simple à cartouche (type John Crane 2100 ou équivalent)
Roulements : À billes graissés à vie (ou régreasables sur demande)

Page 4-5 – Maintenance préventive
3.1 Vidange et remplacement de l'huile de roulement
Procédure :
Arrêter la pompe et couper l'alimentation électrique.
Consigner l'équipement (Lockout/Tagout).
Placer un bac de récupération sous le bouchon de vidange.
Dévisser le bouchon inférieur du carter roulement (clé 17 mm).
Laisser égoutter 10-15 min.
Resserrer le bouchon + remplir par le trou supérieur avec huile ISO VG 68 (environ 0,8 L).
Contrôler le niveau via la mire ou la jauge.
Fréquence : Toutes les 4 000 heures ou tous les 12 mois (premier terme atteint).

3.2 Inspection des joints mécaniques
Vérifier l'absence de fuites excessives (> 5 gouttes/min).
Contrôler l'usure de la face frottante (max. 0,5 mm de rainure).
Nettoyer le plan de joint si présence de dépôts. Fréquence : Inspection visuelle tous les 3 mois – Remplacement préventif tous les 18-24 mois selon analyse vibratoire.

3.3 Contrôle de l'alignement et des vibrations
Utiliser un laser d'alignement ou comparateurs.
Tolérance max : 0,05 mm radial / 0,03 mm axial.
Mesure vibratoire : norme ISO 10816-3 – Classe 2 (max 4,5 mm/s RMS). Fréquence : Après installation + tous les 6 mois.

Page 6-7 – Procédures détaillées
4.1 Procédure complète de vidange huile roulements
(Étapes détaillées comme ci-dessus, avec astuce : "Toujours purger l'air en faisant tourner manuellement l'arbre après remplissage.")

4.2 Remplacement garniture mécanique
Vidanger le corps de pompe.
Démonter le support moteur (6 vis M16).
Retirer l'impeller (écrou inverse à gauche).
Extraire l'ancienne garniture.
Installer la nouvelle (lubrifier légèrement les joints toriques avec silicone).
Remonter en respectant le serrage : 45 Nm pour l'écrou impeller.

Page 8 – Fréquences recommandées (tableau)
Opération
Fréquence
Référence page
Inspection visuelle générale
Hebdomadaire
-
Contrôle vibrations / température
Mensuel
5
Vidange huile roulements
4 000 h ou 12 mois
4
Inspection garniture mécanique
Trimestriel
5
Remplacement garniture (préventif)
18-24 mois ou selon usure
7
Alignement complet
Après montage + semestriel
5
Nettoyage filtre aspiration
Selon encrassement
6

Page 9 – Signes d'alerte
Fuite au niveau garniture -> usure faces ou pression trop élevée.
Vibration anormale (> 4,5 mm/s) -> désalignement, roulement fatigué.
Surchauffe roulements (> 80 deg) -> manque de graisse ou surcharge.
Bruit anormal -> cavitation ou roulement HS.
"""

create_pdf("data/pdfs/manuel_pompe_pcx150.pdf", content)
print("PDF généré avec succès dans data/pdfs/")
