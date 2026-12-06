# Pioneer Clicker, Step 5: Prices That Grow (the Finished Game)
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 4.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Pioneer Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48
cost_font = pygame.font.Font(None, 32)
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load Pete's picture and the Store logo (the upgrade button).
# Pete's file is 535 x 466 pixels, too big for the window, so we shrink it.
click_img = pygame.image.load("pete.png")
store_img = pygame.image.load("Store.png")
click_img = pygame.transform.scale(click_img, (300, 261))
ppc_upgrade_img = pygame.image.load("cookie.png")
ppc_upgrade_img = pygame.transform.scale(ppc_upgrade_img, (120, 120))
pps_upgrade_img = store_img

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(topleft=(150, 30))    # Pete sits near the top
ppc_upgrade_rect = ppc_upgrade_img.get_rect(topleft=(120, 540))
pps_upgrade_rect = pps_upgrade_img.get_rect(topleft=(340, 540))

# === GAME VARIABLES ===
score = 0     # How many points the player has earned
ppc = 1       # Points Per Click, how much each click is worth
pps = 0       # Points Per Second, earned automatically
ppc_cost = 100
pps_cost = 500
elapsed_ms = 0

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Did the player click on Pete?
            # collidepoint checks if the mouse position is inside the rect.
            if click_rect.collidepoint(event.pos):
                score = score + ppc          # Reward the player with ppc points

            # Did the player click on the PPC upgrade and have enough score?
            if ppc_upgrade_rect.collidepoint(event.pos) and score >= ppc_cost:
                score = score - ppc_cost     # Pay the cost
                ppc = ppc + 1                # Each click is now worth one more point
                ppc_cost = int(ppc_cost * 1.5)

            # Did the player click on the PPS upgrade and have enough score?
            if pps_upgrade_rect.collidepoint(event.pos) and score >= pps_cost:
                score = score - pps_cost     # Pay the cost
                pps = pps + 1                # Earn one point every second
                pps_cost = int(pps_cost * 1.5)

    # Add automatic points once for every elapsed second.
    elapsed_ms += clock.get_time()
    while elapsed_ms >= 1000:
        score += pps
        elapsed_ms -= 1000

    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((255, 255, 255))             # White. Colors are (Red, Green, Blue).

    # blit means "paste this image onto the screen at this position".
    screen.blit(click_img, click_rect)

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (100, 410))
    screen.blit(font.render(f"PPS: {pps}", True, (0, 0, 0)), (340, 410))
    screen.blit(ppc_upgrade_img, ppc_upgrade_rect)
    screen.blit(pps_upgrade_img, pps_upgrade_rect)
    ppc_cost_text = cost_font.render(f"Cost: {ppc_cost}", True, (0, 0, 0))
    pps_cost_text = cost_font.render(f"Cost: {pps_cost}", True, (0, 0, 0))
    screen.blit(ppc_cost_text, ppc_cost_text.get_rect(midtop=(ppc_upgrade_rect.centerx, 663)))
    screen.blit(pps_cost_text, pps_cost_text.get_rect(midtop=(pps_upgrade_rect.centerx, 663)))

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

    # Wait so the loop runs at most 60 frames per second.
    # Without this, the game runs as fast as your computer allows.
    clock.tick(60)

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

# ----- end of Step 5 -----