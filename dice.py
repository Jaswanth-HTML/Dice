import pygame
import random
import sys

# --- 1. CONFIGURATION & SETUP ---
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Dice Roller")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
DARK_GRAY = (50, 50, 50)
LIGHT_GRAY = (220, 220, 220)

# Fonts
font_large = pygame.font.SysFont('Arial', 40, bold=True)
font_medium = pygame.font.SysFont('Arial', 24)

# Dice Variables
DICE_SIZE = 120
DICE_X = (WIDTH - DICE_SIZE) // 2
DICE_Y = 100
DOT_RADIUS = 10
DOT_OFFSET = DICE_SIZE // 4 # Offset from the edge for dot placement

# --- 2. HELPER FUNCTIONS ---

def draw_text(text, font, text_col, x, y, center=False):
    """Draws text on the screen."""
    img = font.render(text, True, text_col)
    if center:
        rect = img.get_rect(center=(x, y))
        screen.blit(img, rect)
    else:
        screen.blit(img, (x, y))

def draw_dice_face(surface, dice_value, x, y, size, dot_rad, offset):
    """Draws a specific dice face (1-6) at the given coordinates."""
    
    # 1. Draw the main white square (the die)
    dice_rect = pygame.Rect(x, y, size, size)
    pygame.draw.rect(surface, WHITE, dice_rect, border_radius=15)
    pygame.draw.rect(surface, DARK_GRAY, dice_rect, 4, border_radius=15) # Border
    
    # Dot positions relative to the dice center (size/2)
    center = (x + size // 2, y + size // 2)
    
    # Dot positions relative to the top-left corner
    dots = {
        'TL': (x + offset, y + offset),         # Top Left
        'TR': (x + size - offset, y + offset),  # Top Right
        'CL': (x + offset, center[1]),          # Center Left
        'CR': (x + size - offset, center[1]),   # Center Right
        'BL': (x + offset, y + size - offset),  # Bottom Left
        'BR': (x + size - offset, y + size - offset), # Bottom Right
        'C': center, # Center
    }

    # Define which positions are needed for each dice value
    if dice_value == 1:
        points = ['C']
    elif dice_value == 2:
        points = ['TL', 'BR']
    elif dice_value == 3:
        points = ['TL', 'C', 'BR']
    elif dice_value == 4:
        points = ['TL', 'TR', 'BL', 'BR']
    elif dice_value == 5:
        points = ['TL', 'TR', 'BL', 'BR', 'C']
    elif dice_value == 6:
        points = ['TL', 'TR', 'BL', 'BR', 'CL', 'CR']
    else:
        points = [] # Handle initial state or error

    # Draw all required dots
    for p in points:
        pygame.draw.circle(surface, BLACK, dots[p], dot_rad)


# --- 3. MAIN GAME LOOP ---
def run_game():
    current_roll = 1 # Start with a 1
    running = True

    # Define the Roll Button
    button_rect = pygame.Rect(200, 300, 200, 50)
    button_color = RED

    while running:
        # Fill background
        screen.fill(LIGHT_GRAY)

        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                
                # Check if the Roll button was clicked
                if button_rect.collidepoint(mouse_pos):
                    # Roll the die (generate a random number)
                    current_roll = random.randint(1, 6)
                    print(f"Rolled a: {current_roll}")


        # --- DRAWING ---
        
        # 1. Draw the Dice
        draw_dice_face(screen, current_roll, DICE_X, DICE_Y, DICE_SIZE, DOT_RADIUS, DOT_OFFSET)

        # 2. Draw the Button
        # Change button color slightly when hovering for better UX
        if button_rect.collidepoint(pygame.mouse.get_pos()):
            button_color = RED
        else:
            button_color = DARK_GRAY

        pygame.draw.rect(screen, button_color, button_rect, border_radius=10)
        
        # Draw button text
        draw_text("ROLL DICE", font_medium, WHITE, button_rect.centerx, button_rect.centery, center=True)
        
        # 3. Draw the result text
        draw_text(f"Result: {current_roll}", font_large, BLACK, WIDTH//2, 50, center=True)

        # Update the full display
        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    run_game()