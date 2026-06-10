# AI-Driven Car Simulator
**Mo Eskandari**

---

## Table of Contents

1. [Analysis](#analysis)
   - Problem Statement
   - Target Users
   - Requirements Interview
   - Current Systems and Limitations
   - Extension Objectives
   - Proposed Solution
2. [Design](#design)
   - Architecture Overview
   - User Interface Design
   - Input and Output Design
   - Flowchart Diagrams
   - Exception Handling
   - Algorithm Design (Pseudocode)
   - Data Structures
   - System Limitations
3. [Technical Solution](#technical-solution)
4. [Testing](#testing)
5. [Appraisal](#appraisal)
   - User Feedback
   - Improvements Identified
   - Objectives vs Outcomes
6. [Resources](#resources)

---

## Analysis

### Problem Statement

There is no accessible AI car simulator that gives the general public a genuine, hands-on understanding of how autonomous driving works. What exists splits into two extremes: professional research tools that require specialist hardware and deep technical knowledge, and simplified demos so stripped-back they fail to show how real AI behaviour develops. Neither works well as a learning or demonstration tool.

This project fills that gap. The aim was to build a simulator where a user draws their own race track and then watches AI-controlled cars learn to drive it from scratch, getting smarter with each generation, with no prior AI knowledge required to use it.

The simulator also serves an educational purpose: it makes the decision-making process of a neural network visible in real time, giving users a concrete way to understand concepts like sensor data, fitness evaluation, and evolutionary learning.

---

### Target Users

The simulator is suited to four groups:

1. **Computer science and AI students** who want to see how theoretical concepts apply in practice. The simulator makes neural networks and genetic algorithms tangible rather than abstract.

2. **Game developer students** looking to understand how AI-driven character or vehicle behaviour works. The project provides a working reference implementation they can study and build on.

3. **Teachers and instructors** who want an interactive demonstration tool for AI and machine learning topics. It requires no setup beyond running the program.

4. **AI enthusiasts** who want to experiment with neural networks without writing one from scratch. Users can adjust the NEAT configuration file to change how the AI evolves and observe the effect directly.

---

### Requirements Interview — Mr Williams, Computer Science Teacher

**Educational Goals**

*What are the primary educational objectives of an AI car simulator?*
To show how AI can be applied in a driving simulator environment.

*How can the simulator effectively engage users and promote learning?*
By being interactive and giving real feedback.

**Target Audience**

*Who should the intended audience be?*
AI enthusiasts, educators, and coders.

*What age group should it target?*
I would say 11 and above.

*Should users have any background knowledge before using it?*
An understanding of what is happening prior to use, but apart from that, no.

**Features and Functionality**

*What features should it include to support educational goals?*
Configurability, feedback at all stages, and a visible outcome of some kind.

*How can the simulator represent real-world challenges effectively?*
Maybe include built-in tracks based on real F1 circuits.

**User Interaction**

*What types of interaction should the simulator support?*
Good response to user input and clear feedback.

*How can it guide users through AI concepts?*
Tips at each stage to assist with the tool.

*Are there opportunities for collaborative use?*
Possibly a challenge to see who can create the best track, though there are no obvious multi-user requirements beyond that.

**Programme Integration**

*Are there specific topics the simulator should address?*
Including the physics and maths involved would strengthen it.

**Accessibility**

*How can it stay accessible for users with varying backgrounds?*
Include mouse controls so keyboard-only use is not required.

---

### Current Systems and Limitations

Accessible AI car simulators for the general public are rare. Most existing options fall into one of two categories. Industry-level tools are built for research teams with specialist knowledge and equipment. Simplified educational simulations, on the other hand, often lack the depth needed to meaningfully represent how autonomous driving AI actually works.

The four key limitations of current systems are:

- **Accessibility.** Most simulators target professionals and require advanced technical knowledge to operate.
- **Realism.** Simplified educational tools often cannot represent the real challenges autonomous vehicles face.
- **Interactivity.** Limited user control makes it harder to explore how different inputs affect AI behaviour.
- **Customisation.** Without the ability to change parameters, users cannot experiment meaningfully.

---

### Extension Objectives

These are features identified for future development beyond the core version:

- **Dynamic obstacles.** Users could add movable objects to the track, forcing the AI to react to hazards it has not seen before.
- **Multiplayer and leaderboards.** A scoring system showing lap times, generation count, and number of cars per generation would let users compete against each other's tracks.
- **Car-to-car collision avoidance.** The AI would need to learn not just to stay on track but to avoid other cars simultaneously.
- **Track customisation.** Users could change background colour, track colour, and add surface types (gravel, grass) that affect car speed.
- **Car customisation.** Users could change the size, colour, and shape of their car.

---

### Proposed Solution

The simulator is built in Python using two main libraries: Pygame for graphics and user interaction, and NEAT (NeuroEvolution of Augmenting Topologies) for the AI.

The program works in two phases. First, the user draws a custom track using a freehand drawing tool. Second, the simulator loads that track and runs a population of AI-controlled cars on it. Each car uses five distance sensors to detect how far it is from the track boundaries and feeds those readings into a neural network. The network outputs a steering and speed decision. Cars that travel further before crashing score higher fitness, and NEAT uses those scores to evolve the next generation of neural networks.

The key features are:

- Custom track creation through a freehand drawing interface
- AI-controlled cars driven entirely by evolved neural networks
- Real-time sensor visualisation (red lines showing what each car can "see")
- Live stats: current generation, cars still alive, and best distance reached
- Configurable NEAT parameters via a plain-text config file

---

## Design

### Architecture Overview

The program is split into two Python files.

**track_draw.py** handles the track creation phase. The user draws a track on a blank canvas using keyboard and mouse controls, then saves it as a PNG image. That image becomes the track for the simulation.

**run_simulation.py** handles the AI simulation phase. It loads the saved track, creates a population of cars controlled by neural networks, runs the NEAT evolution loop for up to 100 generations, and displays the results in real time.

[IMAGE: Hierarchy chart showing the two main modules and their sub-functions]

---

### Function Overview

#### track_draw.py

| Function | Purpose |
|---|---|
| `save_as_png(surface, filename)` | Saves the current drawing canvas as a PNG file. |
| `flood_fill(surface, x, y, target_color, fill_color)` | Fills an enclosed area on the canvas with a specified colour, using a stack-based flood fill algorithm. |
| `draw_button(surface, text, button_rect)` | Draws a labelled button onto the canvas surface. |
| `draw_instructions(surface)` | Overlays a semi-transparent instruction panel on screen. |
| `run()` | Main loop: initialises Pygame, handles all user input events, manages drawing state, and exits when the user saves the track. |

**track_draw.py** is the user-facing front end of the simulation. It gives users a blank canvas to design their own track and handles all drawing, filling, erasing, and saving. When the user saves and exits, the PNG image it produces is what the simulator uses as the race track.

---

#### run_simulation.py

| Function / Class | Purpose |
|---|---|
| `Vehicle` class | Represents a single AI-controlled car. Stores position, angle, speed, sensor data, and fitness. |
| `Vehicle.check_lap_completion()` | Detects when the car crosses the finish line and increments the lap counter. |
| `Vehicle.rotate_and_center_image()` | Rotates the car sprite around its centre point for accurate rendering. |
| `Vehicle.draw(screen)` | Draws the rotated car image to the screen. |
| `Vehicle.draw_sensors(screen, game_map)` | Draws the five red sensor lines extending from the car. |
| `Vehicle.update_position_and_check_collision(game_map)` | Moves the car and checks each corner against the track image for collisions. Sets `alive = False` on contact. Also detects spinning (high angle change, low movement). |
| `Vehicle.calculate_corners(new_position, rad_angle)` | Calculates the four corner positions of the car's bounding box at its current angle, used for collision detection. |
| `Vehicle.adjust_angle_and_speed(decision)` | Applies a LEFT, RIGHT, ACCELERATE, or DECELERATE command from the neural network to the car's state. |
| `Vehicle.get_sensor_data(game_map)` | Casts five rays at angles -90, -45, 0, +45, +90 degrees and returns the distance to the nearest track boundary on each ray. |
| `Vehicle.is_alive()` | Returns whether the car has crashed. |
| `Vehicle.get_fitness()` | Returns the total distance the car has travelled, used as its NEAT fitness score. |
| `draw_text(surface, text, position, font, color)` | Renders a text label onto a surface. |
| `evaluate_genomes(genomes, config)` | The NEAT evaluation function. Runs the simulation for one generation, updates fitness scores, and removes crashed or lap-completing cars. |
| Main block | Loads the NEAT config, creates the population, adds reporters, and runs evolution for up to 100 generations. |

**run_simulation.py** is the core of the project. It wires together Pygame rendering, vehicle physics, sensor calculations, and the NEAT algorithm into a single simulation loop. This file is where the AI actually learns.

---

### User Interface Design

#### Track Drawing Interface

[IMAGE: Initial track drawing screen — blank white canvas with "Show Instructions" button in the top right corner and a checkered flag marking the start/finish position]

When the program launches, the user sees a blank white canvas. A "Show Instructions" button sits in the top right corner. A checkered flag is placed at the car's starting position, showing the user exactly where to start and finish their track so the cars do not immediately crash when they spawn.

[IMAGE: Instruction overlay panel showing all available drawing controls]

Clicking the button toggles an instruction panel on and off. The controls are:

- Hold **W** to draw thin lines
- Hold **Q** to draw thick lines
- Hold **E** to erase
- Hold **F** and click inside a bounded area to fill it black
- Press **S** to save the track and start the simulation

Lines must form a closed loop that passes over the checkered flag.

[IMAGE: Example track drawn by a user using thick and thin lines, with the interior filled black]

---

#### Simulation Interface

[IMAGE: Simulation running — multiple cars on the track with red sensor lines, generation count, alive count, and best distance shown in the top left]

Once the user saves their track, the simulation starts automatically. The background becomes the track image the user drew. Cars spawn at the checkered flag position and begin driving.

The top-left corner of the screen shows three live stats:
- Current generation number
- Number of cars still alive
- Best distance reached by any car in the current generation

Each car has five red lines projecting from it: these are the sensor rays. They show exactly what information the neural network is receiving. As cars evolve and get better at navigating, the sensor lines become more purposeful to observe.

---

### Input and Output Design

**Track Drawing Interface**

- Input: mouse movement (drawing), mouse click (flood fill, button), keyboard keys (W, Q, E, F, S)
- Output: real-time track preview on canvas, error messages if flood fill fails, PNG file on save

**Simulation Interface**

- Input: track PNG loaded automatically, NEAT config file, sensor readings computed each frame
- Output: rendered simulation window, live stats overlay, console output showing generation progress

---

### Flowchart Diagrams

[IMAGE: Track Drawing Process flowchart — shows the main loop: load canvas → display interface → user draws/erases/fills using keys and mouse → save on S key press → exit]

[IMAGE: Car Simulation Process flowchart — shows the NEAT loop: initialise population → for each genome, create vehicle and network → run simulation loop → evaluate fitness → NEAT selects and evolves next generation → repeat]

---

### Exception Handling

**Configuration File Validation**
The program checks whether the NEAT configuration file exists at the expected path before initialising. If it is missing, a `FileNotFoundError` is raised with a message indicating where the file should be placed.

**Track Image Validation**
Before loading the track, the program checks whether the PNG file exists and is readable. If the file is missing or corrupted, an `IOError` is raised.

**Pygame Initialisation**
Pygame must initialise successfully for the program to run. Any failure here terminates the program with an informative message.

**Flood Fill Boundary Handling**
The flood fill algorithm is wrapped in a try/except block. If the algorithm attempts to access a pixel outside the canvas boundaries (which happens when the user tries to fill an area that is not properly enclosed), it catches the exception and displays the error message "Lines must touch to fill an enclosed area" in red at the bottom of the screen rather than crashing.

**Sensor and Neural Network Inputs**
Sensor values are bounded by `MAX_SENSOR_DISTANCE`. The collision detection loop checks screen boundaries before sampling pixel colours, preventing out-of-bounds pixel access.

---

### Algorithm Design (Pseudocode)

#### Flood Fill

```
PROCEDURE flood_fill(surface, x, y, target_color, fill_color):
    TRY:
        pixels_to_check ← [(x, y)]

        WHILE pixels_to_check is not empty:
            (current_x, current_y) ← remove last element from pixels_to_check

            IF surface.get_at(current_x, current_y) = target_color THEN
                surface.set_at(current_x, current_y) ← fill_color
                ADD (current_x+1, current_y) to pixels_to_check
                ADD (current_x-1, current_y) to pixels_to_check
                ADD (current_x, current_y+1) to pixels_to_check
                ADD (current_x, current_y-1) to pixels_to_check

    EXCEPT Exception:
        error_message ← "Lines must touch to fill enclosed area."
        OUTPUT error_message
```

The algorithm starts at the clicked pixel and works outwards, colouring matching pixels and queuing their neighbours. The try/except block handles cases where the cursor leaves the canvas boundary, which would otherwise raise an unhandled index error.

---

#### Get Sensor Data

```
FUNCTION get_sensor_data(game_map) → sensor_data:
    sensor_data ← []

    FOR angle IN [-90, -45, 0, 45, 90]:
        distance ← 0
        x, y ← self.rect.center
        rad_angle ← radians(self.angle + angle)

        WHILE distance < MAX_SENSOR_DISTANCE:
            x ← x + cos(rad_angle)
            y ← y + sin(rad_angle)

            IF (x, y) is outside screen bounds THEN BREAK
            IF game_map.get_at(x, y) = COLLISION_COLOR THEN BREAK

            distance ← distance + 1

        APPEND distance to sensor_data

    RETURN sensor_data
```

Each sensor casts a ray from the car's centre in a fixed direction relative to the car's heading. The ray steps one pixel at a time until it either hits a white pixel (track boundary) or reaches the maximum sensor range. The returned distances are the five input values fed into the neural network.

---

#### Calculate Corners

```
FUNCTION calculate_corners(new_position, rad_angle):
    corner_distance ← 25  # half the vehicle image size

    left_top     ← [new_position[0] + cos(angle + 45°)  * corner_distance,
                    new_position[1] + sin(angle + 45°)  * corner_distance]
    right_top    ← [new_position[0] + cos(angle - 45°)  * corner_distance,
                    new_position[1] + sin(angle - 45°)  * corner_distance]
    left_bottom  ← [new_position[0] + cos(angle + 135°) * corner_distance,
                    new_position[1] + sin(angle + 135°) * corner_distance]
    right_bottom ← [new_position[0] + cos(angle - 135°) * corner_distance,
                    new_position[1] + sin(angle - 135°) * corner_distance]

    self.corners ← [left_top, right_top, left_bottom, right_bottom]
```

Corner positions are recalculated each frame relative to the car's current angle, so collision detection always matches the actual orientation of the sprite on screen.

---

#### Update Position and Check Collision

```
FUNCTION update_position_and_check_collision(game_map):
    rad_angle  ← radians(self.angle)
    delta_x    ← cos(rad_angle) * self.speed
    delta_y    ← sin(rad_angle) * self.speed
    new_position ← [self.position[0] + delta_x, self.position[1] + delta_y]

    calculate_corners(new_position, rad_angle)

    FOR corner IN self.corners:
        IF corner is outside screen bounds THEN
            self.alive ← False
            RETURN

        IF game_map.get_at(corner) = COLLISION_COLOR THEN
            self.alive ← False
            RETURN

    self.position  ← new_position
    self.rect.center ← new_position
    self.distance_traveled ← self.distance_traveled + hypot(delta_x, delta_y)

    IF self.frames >= 10 THEN
        IF self.angle_change > 300 AND self.distance_moved < 5 THEN
            self.alive ← False  # spinning detection
        RESET angle_change, distance_moved, frames
    ELSE:
        self.frames ← self.frames + 1

    self.last_angle ← self.angle
    draw_sensors(screen, game_map)
```

The spinning detection check handles a common failure mode: a car that spins in place accumulates a high total angle change but very little actual movement. Without this check, spinning cars would remain alive indefinitely and block the generation from progressing.

---

#### Adjust Angle and Speed

```
FUNCTION adjust_angle_and_speed(decision):
    IF decision = 'LEFT'       THEN self.angle ← self.angle - 10
    IF decision = 'RIGHT'      THEN self.angle ← self.angle + 10
    IF decision = 'ACCELERATE' THEN self.speed ← min(self.speed + 2, 30)
    IF decision = 'DECELERATE' THEN self.speed ← max(self.speed - 2, 12)

    self.angle ← self.angle MOD 360
```

Speed is capped between 12 and 30 to prevent cars from either stopping completely or moving too fast for the sensor data to respond meaningfully.

---

#### Evaluate Genomes (NEAT Main Loop)

```
FUNCTION evaluate_genomes(genomes, config):
    generation_count ← generation_count + 1
    OUTPUT "Generation {generation_count}"

    Initialise Pygame screen
    Load and scale track image
    Initialise font

    FOR each genome IN genomes:
        genome.fitness ← 0
        network ← FeedForwardNetwork.create(genome, config)
        vehicle ← new Vehicle("car.png")
        APPEND vehicle, network, genome to respective lists

    WHILE vehicles list is not empty:
        Handle Pygame quit event

        Draw track image and checkered flag
        Display generation count, alive count, best distance

        FOR each vehicle:
            sensor_readings ← vehicle.get_sensor_data(track_image)
            output          ← network.activate(sensor_readings)
            decision        ← action with highest output value (LEFT/RIGHT/ACCELERATE/DECELERATE)

            vehicle.adjust_angle_and_speed(decision)
            vehicle.update_position_and_check_collision(track_image)

            IF vehicle is alive:
                vehicle.distance_traveled ← vehicle.distance_traveled + vehicle.speed
                genome.fitness ← vehicle.get_fitness()

                IF vehicle.lap_count >= 2:
                    REMOVE vehicle, network, genome from lists

            ELSE:
                REMOVE vehicle, network, genome from lists

        Draw all remaining vehicles
        Update display
        Cap frame rate at 60 FPS
```

NEAT uses the fitness scores collected here (distance travelled) to select the best-performing genomes for reproduction. Over generations, the neural networks that make better steering decisions are more likely to survive and pass their structure on to the next generation.

---

### Data Structures

**Track representation**
The track is a Pygame surface loaded from a PNG file. White pixels represent track boundaries. The simulation reads pixel colours directly to detect collisions — no separate collision mesh is needed.

**Vehicle object**
Each car is an instance of the `Vehicle` class. Its key attributes are:

| Attribute | Type | Purpose |
|---|---|---|
| `position` | list [x, y] | Current centre position on screen |
| `angle` | float | Heading in degrees (0-359) |
| `speed` | float | Current speed (12-30) |
| `alive` | bool | Whether the car is still active |
| `distance_traveled` | float | Total distance moved (used as fitness) |
| `sensors` | list | Cached sensor distances |
| `corners` | list | Current corner positions for collision detection |
| `lap_count` | int | Number of completed laps |

**Sensor data**
Five floating-point distances, one per sensor angle (-90, -45, 0, +45, +90 degrees). These are the inputs to the neural network each frame.

**Neural network**
A NEAT feedforward network with 5 inputs (sensor distances), 0 fixed hidden nodes (NEAT adds these during evolution), and 4 outputs (LEFT, RIGHT, ACCELERATE, DECELERATE). The network with the highest output value for a given set of sensor readings determines the car's action.

**Game map**
The track PNG loaded as a Pygame surface. It is used both for rendering the background and as the collision map. Reading pixel colours directly from the surface is efficient enough for real-time use.

---

### System Limitations

- The AI algorithm is a relatively simple implementation of NEAT. More complex track layouts may require longer training times and careful tuning of the config file.
- The interface is functional rather than polished. It works well as a learning and demonstration tool, but lacks the visual finish of commercial software.
- Advanced features (multiplayer, dynamic obstacles, real-time learning controls) are not implemented in the current version.
- The simulator requires Python with Pygame and NEAT-Python installed. Dependency conflicts between Python versions or operating systems can affect setup.

---

## Technical Solution

The full source code is available at: [https://github.com/moeskandari/ai-self-driving-car-neat](https://github.com/moeskandari/ai-self-driving-car-neat)

The project consists of two Python files:
- `track_draw.py` — the track drawing tool
- `run_simulation.py` — the NEAT simulation
- `config.txt` — the NEAT algorithm configuration
- `car.png`, `checked flag.png` — sprite assets

To run the project:

```bash
pip install pygame neat-python
python run_simulation.py
```

The program starts with the track drawing tool. Draw a closed track that passes over the checkered flag, then press **S** to save and start the simulation.

Key implementation details:

- Collision detection reads pixel colours directly from the track surface — white pixels are boundaries, anything else is driveable.
- The sensor system casts rays using trigonometry (cos/sin) from the car's centre at five fixed angles relative to its heading.
- Corner-based collision detection (rather than centre-point detection) means the car genuinely needs to keep its full body on the track.
- The spinning detection mechanism removes cars that turn in circles without making progress, preventing them from occupying a generation slot indefinitely.
- The NEAT config sets `num_inputs = 5` and `num_outputs = 4`, with a population of 30 per generation and a fitness threshold high enough that the simulation runs for the full 100 generations unless a car completes two laps first.

---

## Testing

The development process involved a series of bugs that required diagnosis and fixing. The main issues encountered and how they were resolved:

---

**Bug 1: `TypeError: cannot unpack non-iterable DefaultGenome object`**

The initial iteration over the NEAT population used `for genome_id, genetic in ai_controller.genetic`, which assumed the population returned key-value pairs. The NEAT library returns `DefaultGenome` objects directly, not tuples. The fix was to iterate over `population.values()` directly.

---

**Bug 2: Cars not appearing on screen**

The `ai_controller` object was not being passed correctly to the `Game` class, so the draw method could not access the cars list. The fix was to ensure the `ai_controller` was instantiated in the main function and passed to `Game` before the main loop started.

---

**Bug 3: Track image not rendering**

The `render()` method was being called outside the main game loop, so it only executed once on startup rather than every frame. Adding debug print statements confirmed the method was not being reached. Moving the `self.render()` call inside the `while running` loop fixed the issue.

---

**Bug 4: Car sprite offset from sensor position**

Pygame positions images from their top-left corner by default. The sensor lines were drawn from the car's actual centre, but the image was being drawn from the wrong origin point, so they visually separated. Recalculating the blit position using the rotated image's `get_rect(center=...)` method fixed the alignment.

[IMAGE: Before fix — car sprite offset from the red sensor lines / After fix — sprite and sensors correctly aligned]

---

**Bug 5: Cars dying before hitting any boundary**

The NEAT config's fitness threshold was too low. The simulation was terminating early because it considered the population already trained. Raising the threshold allowed the full evaluation loop to run correctly.

---

**Bug 6: Fitness not updating between generations**

The fitness increment was placed outside the "vehicle is alive" check. Cars that had crashed were still having their fitness updated, so the values passed to NEAT were meaningless. Moving the fitness update inside `if vehicle.is_alive()` fixed the selection process.

---

**Bug 7: Cars unable to pass through narrow sections**

The collision corner distance was set wider than the actual sprite size. Cars were dying in gaps they could visually fit through. Reducing the `corner_distance` value from an overestimate to exactly half the vehicle image size (25 pixels) fixed the issue.

[IMAGE: Comparison showing cars stuck at a narrow section before the fix, then navigating it correctly after]

---

## Appraisal

### User Observation — Track Drawing and Simulation

To evaluate the program against its design objectives, I observed a user run the simulator from start to finish and took screenshots at each stage.

[IMAGE: User opens the program — blank white canvas with "Show Instructions" button and checkered flag visible]

The user clicked "Show Instructions" to see the available tools before drawing.

[IMAGE: Instruction overlay panel displayed on screen]

The user began drawing a track using thin lines (holding W and moving the mouse). They then erased a section and redrew it to increase the difficulty, then used the fill tool to colour the track black.

[IMAGE: Completed track drawn by the user with interior filled]

After saving with S, the simulation started automatically.

[IMAGE: Generation 1 — all 30 cars spawning at the starting position, most crashing immediately]

[IMAGE: Generation 9 — one car completing a full lap around the track]

[IMAGE: Generation 12+ — multiple cars completing laps]

---

### Interview — Student New to Computer Science

**Overall experience**
I really enjoyed drawing my own track using the simple instructions provided. Because I drew quite a difficult track, it took many generations for the AI cars to figure it out — but once they completed it, it was thrilling to watch.

**Confusing aspects**
I did not understand why the cars had red lines in front of them, or why some cars in later generations still died at points where earlier cars had made it through.

**Track creation**
I was quite satisfied with the track creation tool. It was easy to use.

**Would you like additional features?**
It would be enjoyable to customise the car's appearance with different styles and colours.

**Understanding the AI learning process**
I could see the cars improving across generations, but I do not have the technical background to understand exactly what is driving that improvement.

**User interface**
I did not interact with the simulator controls once it started, but I found the live stats in the top-left corner interesting — seeing the number of surviving cars drop after a difficult corner was easy to follow.

**Bugs encountered**
On one of the harder tracks, cars occasionally started spinning near the beginning and then stopped rather than learning to turn.

**What did you learn?**
Before using this, I assumed AI was manually programmed for every situation it encounters. Seeing it improve on its own changed how I think about the technology.

---

### Interview — Mr Williams, Computer Science Teacher

**Overall experience**
I enjoyed the concept and how the simulator runs. You can clearly see what the cars are doing depending on the difficulty of the track. Overall, a nice tool.

**Confusing aspects**
The first few uses take a moment to understand, but the purpose becomes clear after a couple of runs.

**Track creation**
The track drawing is a nice feature — it makes the user feel like they are in charge of the tool.

**Would you like additional features?**
It would be better if you could draw a single centreline and have the program generate the full track from that, rather than having to draw both edges manually.

**Sharing custom tracks**
This would make it competitive — users trying to create the most challenging but still completable track.

**Understanding the AI learning process**
Watching the cars regenerate from the best performer of the previous generation is clear, but a few more on-screen prompts explaining what is happening at each stage would help.

**User interaction during simulation**
There is not much to do once the simulator starts, but there does not need to be.

**Suggested additional features**
An end state for the simulation would be satisfying — perhaps showing the final best car's full path and performance data once training completes.

---

### Feedback Summary

Both users found the track creation tool intuitive and engaging. Mr Williams appreciated the pedagogical value; Natasha, despite having no CS background, understood the core concept of the AI improving across generations just from watching.

The two main areas of confusion were:
- What the red sensor lines represent (these could be labelled or explained with a tooltip)
- Why cars in later generations sometimes fail at points earlier cars passed (this is inherent to NEAT's selection mechanism — a point worth explaining in the UI)

The spinning bug Natasha mentioned was addressed during development through the spinning detection mechanism described in the testing section.

---

### Improvements Identified for Future Development

Based on the interview feedback, the following improvements would strengthen the simulator:

1. Add a brief on-screen explanation of what the sensor lines represent, triggered the first time the simulation runs.
2. Add an end state to the simulation that displays the best car's complete lap path and performance stats.
3. Streamline track drawing with a single-line input that auto-generates track width.
4. Allow car appearance customisation (colour, shape).
5. Organise periodic track-sharing challenges to build community engagement.

---

### Comparison of Performance Against Core Objectives

**Objective 1: Implement an AI-driven vehicle simulation**
Fully achieved. The NEAT library is integrated correctly and evolves neural networks across up to 100 generations. Car behaviour visibly improves over time.

**Objective 2: Enable navigation on a customisable track**
Fully achieved. Users draw any track they like. Cars navigate the track based on sensor input and collision detection against the user-drawn boundaries.

**Objective 3: Optimise vehicle performance through evolution**
Largely achieved. Fitness scores based on distance travelled give NEAT a clear signal. Cars do demonstrably improve across generations. Fine-tuning the config parameters (mutation rates, population size) could further improve convergence speed on complex tracks.

**Objective 4: Provide user interaction and visualisation tools**
Achieved. The track drawing tool, live stats overlay, and sensor visualisation cover the core requirements. More detailed analytics (speed graphs, neural network topology viewer) would extend this further.

Overall, all four core objectives are met. The simulator does what it was designed to do: it lets anyone, regardless of technical background, draw a track and watch an AI learn to drive it.

---

## Resources

- NEAT configuration documentation: https://neat-python.readthedocs.io/en/latest/config_file.html
- Car and checkered flag images: https://pngtree.com
- Flowchart tool: https://app.diagrams.net
- UML class diagram reference: https://www.youtube.com/watch?v=6XrL5jXmTwM
- Flood fill algorithm: https://en.wikipedia.org/wiki/Flood_fill
- NEAT-Python package: https://pypi.org/project/neat/
- Pygame learning resource: https://realpython.com
- General reference: https://stackoverflow.com | https://github.com | https://en.wikipedia.org/wiki/Neuroevolution_of_augmenting_topologies
