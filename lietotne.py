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

# Attēlu ielāde un izmēru pielāgošana
fona_att = pygame.image.load("platforma.jpg.jpg").convert()
fona_att = pygame.transform.scale(fona_att, (PLATUMS, AUGSTUMS))

speletaja_att = pygame.image.load("nabadzigs.jpg.jpg").convert_alpha()
speletaja_att = pygame.transform.scale(speletaja_att, (60, 60))

monetas_att = pygame.image.load("carona.png.png").convert_alpha()
monetas_att = pygame.transform.scale(monetas_att, (18, 50))

# Spēlētājs un monēta kā taisnstūri
speletajs = pygame.Rect(280, 180, 60, 60)
moneta = pygame.Rect(random.randint(20, PLATUMS - 45), random.randint(50, AUGSTUMS - 60), 18, 50)

punkti = 0
sakuma_laiks = pygame.time.get_ticks()  # Fiksē spēles sākuma laiku milisekundēs
speles_beigas = False
beigu_laiks_sekundes = 0

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True
while darbojas:
    # A) Notikumu pārbaude
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # Spēles darbības notiek tikai tad, ja spēle vēl nav beigusies
    if not speles_beigas:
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

            # Pārbauda, vai sasniegti 100 punkti
            if punkti >= MERKA_PUNKTI:
                speles_beigas = True
                # Aprēķina pagājušo laiku sekundēs (noapaļots līdz 1 ciparam aiz komata)
                beigu_laiks_sekundes = round((pygame.time.get_ticks() - sakuma_laiks) / 1000, 1)

    # D) Zīmēšana uz ekrāna
    ekrans.blit(fona_att, (0, 0))

    if not speles_beigas:
        # Parastais spēles skats
        ekrans.blit(speletaja_att, speletajs)
        ekrans.blit(monetas_att, moneta)

        # Aprēķina pašreizējo laiku sekundēs
        pasreizejais_laiks = round((pygame.time.get_ticks() - sakuma_laiks) / 1000, 1)
        teksts = fonts.render(f"Punkti: {punkti}  |  Laiks: {pasreizejais_laiks}s", True, TEKSTA_KRASA)
        ekrans.blit(teksts, (15, 12))
    else:
        # Uzvaras ekrāns (aptumšo fonu, lai teksts būtu labi salasāms)
        tumss_fons = pygame.Surface((PLATUMS, AUGSTUMS))
        tumss_fons.set_alpha(180)
        tumss_fons.fill((0, 0, 0))
        ekrans.blit(tumss_fons, (0, 0))

        # Izveido un iecentrē abus uzvaras tekstus
        uzvaras_teksts = lielais_fonts.render("Tu esi pabarojis nabadzīgo!", True, UZVARAS_KRASA)
        laika_teksts = fonts.render(f"Spēles ilgums: {beigu_laiks_sekundes} sekundes", True, TEKSTA_KRASA)

        ekrans.blit(uzvaras_teksts, (PLATUMS // 2 - uzvaras_teksts.get_width() // 2, AUGSTUMS // 2 - 40))
        ekrans.blit(laika_teksts, (PLATUMS // 2 - laika_teksts.get_width() // 2, AUGSTUMS // 2 + 15))

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()

