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
