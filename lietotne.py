print("Sveika, pasaule! Drīz te būs mans pygame spēle.")



pygame.init()

# --- 1. IESTATĪJUMI ---
PLATUMS = 600
AUGSTUMS = 400
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
UZVARAS_KRASA = (255, 215, 0)    # Zelta teksts uzvaras ziņojumam
ATRUMS = 5                       # Spēlētāja kustības ātrums
MERKA_PUNKTI = 100               # Cik punkti jāsavāc uzvarai

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Origo_simulators v0.1")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)
lielais_fonts = pygame.font.SysFont("Arial", 32, bold=True)
