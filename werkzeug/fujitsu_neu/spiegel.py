"""Entfernt Schatten und Bodenspiegelung unter Geraeten auf weissem Grund (Fsas-Konfigurator-Titelbilder).
Je Spalte ist die Unterkante des Geraets der tiefste Punkt dunkler als `dunkel_bis` (geglaettet);
alles darunter (ab Kante + `rand`) wird weiss; Spalten ganz ohne Kante werden ganz weiss. Am RX2530 M7 gemessen: bei 150 liegt die Linie glatt
auf der Gehaeusekante, darunter folgt nur der Schattenverlauf (179, 201, 215 ...)."""
import numpy as np, cv2
from PIL import Image
from scipy.ndimage import median_filter
def weg(q, z, dunkel_bis=150, rand=2):
    rgb = np.array(Image.open(q).convert('RGB')); g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY); h, w = g.shape
    low = np.full(w, -1)
    for x in range(w):
        ys = np.where(g[:, x] < dunkel_bis)[0]
        if len(ys): low[x] = ys.max()
    low = median_filter(low, size=9)
    for x in range(w):
        if low[x] >= 0: rgb[low[x] + rand:, x] = 255
        else: rgb[:, x] = 255   # Spalte ohne Geraetekante: nur Grund und Spiegelung
    Image.fromarray(rgb).save(z)
