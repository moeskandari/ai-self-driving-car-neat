import os  # Import the os module 
import neat  # Import the NEAT library 
import pygame  # Import the pygame library for creating games and multimedia applications
import sys  # Import the sys module for system-specific parameters and functions
import math  # Import the math module for mathematical functions
import track_draw  # Import the track_draw module

# Initialize pygame
pygame.init()

# Run the track_draw module to draw the track
track_draw.run()

# Adjusted Constants
SCREEN_WIDTH = 1250  # Set the screen width
SCREEN_HEIGHT = 750  # Set the screen height

VEHICLE_WIDTH = 50  # Set the width of the vehicle
VEHICLE_HEIGHT = 50  # Set the height of the vehicle

# Create the game screen with the specified width and height
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Load and transform the image of the checked flag
checked_flag = pygame.image.load("checked flag.png").convert_alpha()
checked_flag = pygame.transform.scale(checked_flag, (150, 150))  # Scale the image
checked_flag = pygame.transform.rotate(checked_flag, -90)  # Rotate the image 90 degrees

COLLISION_COLOR = (255, 255, 255)  # Set the collision color
MAX_SENSOR_DISTANCE = 250  # Set the maximum sensor distance
generation_count = 0  # Initialize the generation count variable

# Define the Vehicle class
class Vehicle:
    def __init__(self, image_path, start_position=(600, 625)):
        # Initialize vehicle properties
        self.image = pygame.image.load(image_path).convert_alpha()  # Load vehicle image
        self.image = pygame.transform.scale(self.image, (VEHICLE_WIDTH, VEHICLE_HEIGHT))  # Scale vehicle image
        self.position = [600, 625]  # Starting position
        self.angle = 0  # Starting angle
        self.speed = 10  # Starting speed
        self.alive = True  # Initial state of the vehicle
        self.distance_traveled = 0  # Initialize distance traveled
        self.sensors = []  # List to store sensor data
        self.corners = []  # List to store corner positions
        self.rect = self.image.get_rect(center=self.position)  # Rectangle to represent the vehicle's position and size
        self.checked_flag_rect = checked_flag.get_rect(center=(625, 650))  # Rectangle to represent the position and size of the checkpoint flag
        self.max_sensor_distance = 1000  # Maximum sensor distance
        self.angle_change = 0  # Angle change
        self.distance_moved = 0  # Distance moved
        self.frames = 0  # Frame counter
        self.last_angle = self.angle  # Last recorded angle
        self.lap_count = 0  # Lap counter
        self.was_on_flag = True  # Prevents the starting overlap from counting as a lap
        self.total_frames = 0  # Tracks how many frames this car has been alive
       
    def check_lap_completion(self):
        """ Check if the vehicle crosses the checkpoint and increment lap counter. """
        on_flag = pygame.Rect.colliderect(self.rect, self.checked_flag_rect)
        if on_flag and not self.was_on_flag:
            self.lap_count += 1
            self.was_on_flag = True
            return True
        if not on_flag:
            self.was_on_flag = False
        return False
            

    def rotate_and_center_image(self):
        """ Rotate the vehicle's image and adjust the rectangle to keep it centered. """
        # Rotate the image around its center
        rotated_image = pygame.transform.rotate(self.image, -self.angle)
        # After rotation, the size of the rectangle might change, so update rect to match the new size
        self.rect = rotated_image.get_rect(center=self.rect.center)
        return rotated_image

    def draw(self, screen):
        """ Draw the vehicle on the screen. """
        # Rotate and blit the image
        rotated_image = pygame.transform.rotate(self.image, -self.angle)
        new_rect = rotated_image.get_rect(center=self.rect.center)
        screen.blit(rotated_image, new_rect.topleft)

    def draw_sensors(self, screen, game_map):
        """ Draw sensors on the screen. """
        sensor_data = self.get_sensor_data(game_map)  # Get sensor data
        sensor_angles = [-90, -45, 0, 45, 90]  # Angles of sensors relative to the car

        for i, distance in enumerate(sensor_data):
            # Calculate end position of the sensor line
            rad_angle = math.radians(self.angle + sensor_angles[i])
            end_x = self.rect.centerx + math.cos(rad_angle) * distance
            end_y = self.rect.centery + math.sin(rad_angle) * distance

            # Draw the sensor line
            pygame.draw.line(screen, (255, 0, 0), self.rect.center, (end_x, end_y), 1)

    def update_position_and_check_collision(self, game_map):
        """ Update vehicle's position and check for collision. """
        # Calculate the radians for the current angle
        rad_angle = math.radians(self.angle)
        # Update the position based on the angle and speed
        delta_x = math.cos(rad_angle) * self.speed
        delta_y = math.sin(rad_angle) * self.speed
        # New potential position
        new_position = [self.position[0] + delta_x, self.position[1] + delta_y]

        # Calculate corners based on the new potential position
        self.calculate_corners(new_position, rad_angle)
        
        # Check each corner for a collision
        for corner in self.corners:
            if not (0 <= corner[0] < SCREEN_WIDTH and 0 <= corner[1] < SCREEN_HEIGHT):
                self.alive = False  # Collision with the edge of the screen
                return
            
            if game_map.get_at((int(corner[0]), int(corner[1]))) == COLLISION_COLOR:
                self.alive = False  # Collision with the track boundary
                return
        
        # If no collision is detected, update the vehicle's position
        self.position = new_position
        self.rect.center = self.position
        self.distance_traveled += math.hypot(delta_x, delta_y)

        # Check for spinning every n frames
        if self.frames >= 10:  # Check spinning every 10 frames, for example
            if self.angle_change > 300 and self.distance_moved < 5:  # Thresholds for spinning
                self.alive = False

            # Reset counters after checking
            self.angle_change = 0
            self.distance_moved = 0
            self.frames = 0
        else:
            self.frames += 1

        # Update last_angle for the next frame
        self.last_angle = self.angle
        # Check if moving in the wrong direction
        
        self.draw_sensors(screen, game_map)
    
    def calculate_corners(self, new_position, rad_angle):
        """ Calculate corner positions based on the vehicle's position and angle. """
        self.corners = []  # Reset corners

        # Fixed corner distance based on the image size
        corner_distance = 25  # Half of the image size

        # Calculate corners relative to the vehicle's position and angle
        left_top = [new_position[0] + math.cos(math.radians(self.angle + 45)) * corner_distance, 
                    new_position[1] + math.sin(math.radians(self.angle + 45)) * corner_distance]

        right_top = [new_position[0] + math.cos(math.radians(self.angle - 45)) * corner_distance, 
                    new_position[1] + math.sin(math.radians(self.angle - 45)) * corner_distance]

        left_bottom = [new_position[0] + math.cos(math.radians(self.angle + 135)) * corner_distance, 
                    new_position[1] + math.sin(math.radians(self.angle + 135)) * corner_distance]

        right_bottom = [new_position[0] + math.cos(math.radians(self.angle - 135)) * corner_distance, 
                        new_position[1] + math.sin(math.radians(self.angle - 135)) * corner_distance]

        # Update the corners list with the calculated corner positions
        self.corners = [left_top, right_top, left_bottom, right_bottom]

    def adjust_angle_and_speed(self, decision):
        """ Adjust the vehicle's angle and speed based on the given decision. """
        # Adjust angle correctly depending on the decision
        if decision == 'LEFT':
            self.angle -= 10  # Rotate left by 10 degrees
        elif decision == 'RIGHT':
            self.angle += 10  # Rotate right by 10 degrees

        # Ensure angle stays within 0-359 degrees
        if self.angle >= 360:
            self.angle -= 360
        elif self.angle < 0:
            self.angle += 360

        # Adjust speed
        if decision == 'ACCELERATE':
            # Increase speed by 2, up to a maximum of 30
            self.speed = min(self.speed + 2, 30)
        elif decision == 'DECELERATE':
            # Decrease speed by 2, down to a minimum of 12
            self.speed = max(self.speed - 2, 12)

        # Ensure the angle stays within 0-359 degrees
        self.angle %= 360
        
    def get_sensor_data(self, game_map):
        """ Get sensor data based on the game map. """
        sensor_data = []
        for angle in [-90, -45, 0, 45, 90]:
            distance = 0
            x, y = self.rect.center
            rad_angle = math.radians(self.angle + angle)

            while distance < MAX_SENSOR_DISTANCE:
                x += math.cos(rad_angle)
                y += math.sin(rad_angle)
                if not (0 <= x < SCREEN_WIDTH and 0 <= y < SCREEN_HEIGHT) or game_map.get_at((int(x), int(y))) == COLLISION_COLOR:
                    break
                distance += 1
            sensor_data.append(distance)
        return sensor_data

    def is_alive(self):
        """ Check if the vehicle is alive. """
        return self.alive

    def get_fitness(self):
        """ Calculate and return the vehicle's fitness. Lap completers always beat non-completers;
            among completers, fewer frames = higher score. """
        if self.lap_count > 0:
            # 50000 per lap + up to 50000 speed bonus (more remaining frames = faster car)
            return self.lap_count * 50000 + max(0, 1000 - self.total_frames) * 50
        return self.distance_traveled

def draw_text(surface, text, position, font, color=(0, 0, 0)):
    """ Draw text on the screen. """
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, position)

def evaluate_genomes(genomes, config):
    """ Evaluate the genomes using NEAT. """
    # Increment the global generation count
    global generation_count
    clock = pygame.time.Clock()
    generation_count += 1
    # Print the current generation count
    print(f"Generation {generation_count}")
    
    # Initialize pygame and create the game screen
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Load and scale the track image
    track_image = pygame.image.load("Track.png").convert()
    track_image = pygame.transform.scale(track_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Create a font for displaying text on the screen
    font = pygame.font.SysFont('Arial', 20)

    # Initialize lists to store vehicles, neural networks, and genomes
    vehicles = []
    networks = []
    ge = []
    counter = 0 #set some 
    # Loop through each genome
    for _, genome in genomes:
        # Initialize the fitness of the genome to 0
        genome.fitness = 0
        # Create a neural network for the genome
        network = neat.nn.FeedForwardNetwork.create(genome, config)
        # Create a vehicle object with the specified image path and starting position
        vehicle = Vehicle("car.png", start_position=(600, 625))
        # Add the vehicle, network, and genome to their respective lists
        vehicles.append(vehicle)
        networks.append(network)
        ge.append(genome)

    # Main loop for the evaluation process
    while len(vehicles) > 0:
        # Check for events such as quitting the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        counter += 1
        if counter == 1000 : # bring the next generation after limited time 
            break

        # Fill the screen with blue color
        screen.fill((0, 0, 255))
        # Draw the track image on the screen
        screen.blit(track_image, (0, 0))
        # Draw the checked flag image on top of the track
        flag_rect = checked_flag.get_rect(center=(625, 650))
        screen.blit(checked_flag, flag_rect)

        # Display generation and alive vehicle count on the screen
        draw_text(screen, f'Generation: {generation_count}', (10, 20), font)
        draw_text(screen, f'Alive: {len(vehicles)}', (10, 40), font)
        
        # Display the best distance traveled by any vehicle in the current generation
        if ge:
            max_fitness = max([g.fitness for g in ge])
            draw_text(screen, f'Best distance: {max_fitness:.2f}', (10, 60), font)

        # Loop through each vehicle in reverse so removals don't shift unvisited indices
        for x in range(len(vehicles) - 1, -1, -1):
            vehicle = vehicles[x]
            # Get sensor readings for the vehicle
            sensor_readings = vehicle.get_sensor_data(track_image)
            # Activate the neural network and get the output
            output = networks[x].activate(sensor_readings)
            # Decide the action based on the output
            decision = ['LEFT', 'RIGHT', 'ACCELERATE', 'DECELERATE'][output.index(max(output))]
            # Adjust the angle and speed of the vehicle based on the decision
            vehicle.adjust_angle_and_speed(decision)
            # Update the position of the vehicle and check for collision
            vehicle.update_position_and_check_collision(track_image)

            # If the vehicle is still alive, update its fitness
            if vehicle.is_alive():
                # Increment the distance traveled for alive vehicles
                vehicle.distance_traveled += vehicle.speed
                vehicle.total_frames += 1
                # Update the genome's fitness with the vehicle's fitness
                ge[x].fitness = vehicle.get_fitness()

                # Check for lap completion
                if vehicle.check_lap_completion():
                    if vehicle.lap_count >= 2:
                        # Remove the vehicle, network, and genome if it has completed two laps
                        vehicles.pop(x)
                        networks.pop(x)
                        ge.pop(x)
            else:
                # If the vehicle is not alive, remove it and its genome
                vehicles.pop(x)
                networks.pop(x)
                ge.pop(x)

            
        # Draw each vehicle on the screen
        for vehicle in vehicles:
            vehicle.draw(screen)

        # Update the display
        pygame.display.update()
        # Control the frame rate to 60 frames per second
        clock.tick(60)


if __name__ == "__main__":
    # Set the path to the NEAT configuration file
    config_path = os.path.join(os.getcwd(), "config.txt")
    # Load NEAT configuration
    config = neat.config.Config(neat.DefaultGenome, neat.DefaultReproduction,
                                neat.DefaultSpeciesSet, neat.DefaultStagnation,
                                config_path)

    # Create NEAT population
    population = neat.Population(config)
    population.add_reporter(neat.StdOutReporter(True))
    population.add_reporter(neat.StatisticsReporter())

    # Run NEAT to evolve the population
    population.run(evaluate_genomes, 100)  # Run for 100 generations
