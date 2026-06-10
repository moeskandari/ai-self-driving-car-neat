import pygame

# Initialize Pygame
pygame.init()

# Define screen dimensions
SCREEN_WIDTH = 1250
SCREEN_HEIGHT = 750

# Define commonly used colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (200, 200, 200)
LIGHT_GRAY = (220, 220, 220)

# Setup for the button
button_font = pygame.font.SysFont("Arial", 20)  # Create a font object with Arial font and size 20
button_text = "Show Instructions"  # Text to display on the button
button = pygame.Rect(1000, 10, 230, 40)  # Define the button's rectangle area

# Flag to control the display of instructions
show_instructions = False


error_message = ''
# Function to save the current surface to a PNG file
def save_as_png(surface, filename):
    pygame.image.save(surface, filename)  # Use Pygame's image save function
    print(f"Drawing saved as {filename}")

# Function to fill a bounded area with a specified color
# Flag to indicate if there's an error
error_message = ""
def flood_fill(surface, x, y, target_color, fill_color):
    global error_message  # Declare the global error message variable
    try:
        pixels_to_check = [(x, y)]  # Initialize a list of pixels to check, starting with the given coordinates
        while pixels_to_check:  # Loop until there are pixels to check
            current_x, current_y = pixels_to_check.pop()  # Get the current pixel coordinates
            if surface.get_at((current_x, current_y)) == target_color:  # Check if the current pixel color matches the target color
                surface.set_at((current_x, current_y), fill_color)  # Change the pixel's color to the fill color
                # Add neighboring pixels to the list
                pixels_to_check.extend([(current_x + 1, current_y),  # Right
                                        (current_x - 1, current_y),  # Left
                                        (current_x, current_y + 1),  # Down
                                        (current_x, current_y - 1)])  # Up
    
    except Exception:  # Handle any exceptions that might occur
        error_message = "the lines must touch to fill enclosed area:"  # Set the error message
        print(error_message)  # Print the error message if an exception occurs

    
            

# Function to draw a button with text
def draw_button(surface, text, button_rect):
    pygame.draw.rect(surface, LIGHT_GRAY, button_rect)  # Draw the button
    text_surf = button_font.render(text, True, BLACK)  # Create a text surface
    text_rect = text_surf.get_rect(center=button_rect.center)  # Center the text
    surface.blit(text_surf, text_rect)  # Blit the text onto the screen

# Function to toggle the display of instructions
def apper_instructions():
    global show_instructions
    show_instructions = not show_instructions

# Function to draw instructions on the screen
def draw_instructions(surface):
    # Define the instructions as a list of strings
    instructions = [
        "Hold 'w' to draw thin lines",
        "Hold 'q' to draw thick lines",
        "Hold 'e' to erase",
        "Press 's' to save your track",
        "Hold 'f' and click to fill the bounded area",
        "The drawing of your lines has to go over the checked flag",
        "Click on the button to get rid of this message",
    ]
    
    # Create a semi-transparent surface to overlay the instructions on the main surface
    lay_on_Top = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    lay_on_Top.fill((255, 255, 255, 180))  # Make the surface semi-transparent
    
    font = pygame.font.SysFont(None, 24)  # Define the font for rendering text
    
    # Iterate over the instructions and render them onto the semi-transparent surface
    for i, instruction in enumerate(instructions):
        text_surf = font.render(instruction, True, BLACK)  # Render the text with a black color
        lay_on_Top.blit(text_surf, (20, 30 + i * 30))  # Blit the text onto the semi-transparent surface
    
    surface.blit(lay_on_Top, (0, 0))  # Blit the instructions onto the main surface

# Set up the main application window
pygame.display.set_caption("Track Drawing Tool")


# Main function to run the drawing tool
def run():
    global error_message
    
    # Initialize Pygame
    pygame.init()
    
    # Create the main display surface
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Track Drawing")  # Set the window title
    
    # Setup for error messages
    font = pygame.font.SysFont("Arial", 24)  # Use a readable font size

    # Load, scale, and rotate the checked flag image
    checked_flag = pygame.image.load("checked flag.png").convert_alpha()
    checked_flag = pygame.transform.scale(checked_flag, (150, 150))
    checked_flag = pygame.transform.rotate(checked_flag, -90)

    # Create a surface for drawing
    sketch = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))  
    sketch.fill(WHITE)  # Fill the drawing surface with white

    # Variable setup for drawing state
    drawing_thick = False
    drawing_thin = False
    erasing = False
    filling = False
    clock = pygame.time.Clock()

    # Main loop to handle events and draw
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left mouse button
                    if filling:
                        flood_fill(sketch, event.pos[0], event.pos[1], WHITE, BLACK)
                if button.collidepoint(event.pos):
                    apper_instructions()  # Show instructions when the button is clicked
            # Handle mouse motion events
            elif event.type == pygame.MOUSEMOTION:
                if drawing_thick:
                    # Draw a thick line on the sketch surface
                    pygame.draw.line(sketch, BLACK, event.pos, (event.pos[0] - event.rel[0], event.pos[1] - event.rel[1]), 30)
                elif drawing_thin:
                    # Draw a thin line on the sketch surface
                    pygame.draw.line(sketch, BLACK, event.pos, (event.pos[0] - event.rel[0], event.pos[1] - event.rel[1]), 10)
                elif erasing:
                    # Erase part of the sketch surface by drawing a white circle
                    pygame.draw.circle(sketch, WHITE, event.pos, 30)

            # Handle key events
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:
                    # Save the current sketch as an image file and exit the application loop
                    filename = "Track.png"
                    save_as_png(sketch, filename)
                    running = False
                elif event.key == pygame.K_q:
                    # Enable drawing thick lines
                    drawing_thick = True
                elif event.key == pygame.K_e:
                    # Enable the eraser tool
                    erasing = True
                elif event.key == pygame.K_w:
                    # Enable drawing thin lines
                    drawing_thin = True
                elif event.key == pygame.K_f:
                    # Enable the fill tool
                    filling = True

            # Handle key release events
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    # Disable drawing thin lines
                    drawing_thin = False
                elif event.key == pygame.K_e:
                    # Disable the eraser tool
                    erasing = False
                elif event.key == pygame.K_q:
                    # Disable drawing thick lines
                    drawing_thick = False
                elif event.key == pygame.K_f:
                    # Disable the fill tool
                    filling = False


        screen.fill(WHITE)
        screen.blit(sketch, (0, 0))

        if error_message :
            # Display error message at the bottom of the screen
            text_surface = font.render(error_message, True, (255, 0, 0))  # Render error message in red
            screen.blit(text_surface, (50, SCREEN_HEIGHT - 50))

        # Draw the checked flag
        flag_rect = checked_flag.get_rect(center=(625, 650))
        screen.blit(checked_flag, flag_rect)
        
        # Draw the instruction button
        draw_button(screen, button_text, button)

        # Show instructions if the flag is set
        if show_instructions:
            draw_instructions(screen)

        # Update the display
        pygame.display.flip()
        clock.tick(60)  # Cap the frame rate at 60 FPS

    pygame.quit()  # Quit Pygame when the loop exits


if __name__ == "__main__":
    run()
