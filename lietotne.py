print("Sveika, pasaule! Drīz te būs mans pygame spēle.")

import pygame
import random

pygame.init()

# Ekrāna izmēri 
PLATUMS = 600
AUGSTUMS = 400

# Viena spēles rūtiņas (bloka) izmērs un spēles ātrums
BLOKA_IZMERS = 20
ATRUMS = 12  

# Krāsu definīcijas (RGB formātā: Sarkans, Zaļš, Zils)
MELNS = (0, 0, 0)
BALTS = (255, 255, 255)
SARKANS = (213, 50, 80)
ZALS = (0, 255, 0)
ZILS = (50, 153, 213)

# Izveidojam spēles logu un pulksteni kadru skaita kontrolei
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Čūskas spēle (Snake)")
pulkstenis = pygame.time.Clock()

# Teksta fonti rezultātam un paziņojumiem
rezultata_fonts = pygame.font.SysFont("arial", 25)
zinojuma_fonts = pygame.font.SysFont("arial", 30)
