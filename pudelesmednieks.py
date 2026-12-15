import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI ---
PLATUMS = 600
AUGSTUMS = 400
TEKSTA_KRASA = (0, 0, 0)  
ATRUMS = 5                       # Spēlētāja kustības ātrums

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Origo_simulators v0.1")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)

# Attēlu ielāde un izmēru pielāgošana
fona_att = pygame.image.load("platforma.jpg.jpg").convert()
fona_att = pygame.transform.scale(fona_att, (PLATUMS, AUGSTUMS))

speletaja_att = pygame.image.load("nabadzigs.jpg.jpg").convert_alpha()
speletaja_att = pygame.transform.scale(speletaja_att, (60, 60))

monetas_att = pygame.image.load("carona.png.png").convert_alpha()
monetas_att = pygame.transform.scale(monetas_att, (18, 50)) # Šaurāks un garāks izmērs pudelei

# Spēlētājs un monēta kā taisnstūri (izmēri sakrīt ar attēliem!)
speletajs = pygame.Rect(300, 200, 80, 80)
moneta = pygame.Rect(random.randint(50, PLATUMS - 65), random.randint(50, AUGSTUMS - 60), 18, 50)
punkti = 0

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    # A) Notikumu pārbaude
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # B) Spēlētāja kustība ar bultiņām
    taustini = pygame.key.get_pressed()
    if taustini[pygame.K_LEFT] and speletajs.left > 0:
        speletajs.x -= ATRUMS
    if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS
    if taustini[pygame.K_UP] and speletajs.top > 0:
        speletajs.y -= ATRUMS
    if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
        speletajs.y += ATRUMS

    # C) Sadursmes pārbaude
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(50, AUGSTUMS - 60)

    # D) Zīmēšana uz ekrāna
    ekrans.blit(fona_att, (0, 0))
    ekrans.blit(speletaja_att, speletajs)
    ekrans.blit(monetas_att, moneta)

    teksts = fonts.render(f"Punkti: {punkti}", True, TEKSTA_KRASA)
    ekrans.blit(teksts, (15, 12))

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
