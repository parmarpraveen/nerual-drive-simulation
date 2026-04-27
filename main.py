import pygame
from utils import check_collision
from car import Car
from road import Road
from visualizer import NeuralNetworkVisualizer
from network import NeuralNetwork
from metrics import MetricsTracker
from config import *
import json
from buttons import Button

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("NeuralDrive - AI Racing Evolution")

# Initialize metrics tracker
metrics = MetricsTracker()

# Initialize road (Centered at screen center)
road = Road(ROAD_CENTER_X, ROAD_WIDTH, lanecount=ROAD_LANES)
button = Button((0, 0, 100, 50), "Reset", road.reset)

# Initialize player cars (AI-controlled)
player_car = []
for i in range(PLAYER_CAR_COUNT):
    lane = i % road.lanecount
    x = road.get_lane_center(lane)
    y = PLAYER_CAR_START_Y
    car = Car(x, y, PLAYER_CAR_WIDTH, PLAYER_CAR_HEIGHT, PLAYER_CAR_COLOR, 'AI')
    car.acceleration = PLAYER_CAR_ACCELERATION
    car.friction = PLAYER_CAR_FRICTION
    car.max_speed = PLAYER_CAR_MAX_SPEED
    car.turn_speed = PLAYER_CAR_TURN_SPEED
    player_car.append(car)

# Initialize dummy cars (obstacle traffic)
dummy_cars = []
for i in range(DUMMY_CAR_COUNT):
    x = road.get_lane_center(i % road.lanecount)
    y = 300
    dummy_cars.append(Car(x, y, DUMMY_CAR_WIDTH, DUMMY_CAR_HEIGHT, DUMMY_CAR_COLOR, 'dummy'))

# Set alternating dummy speeds
for i, car in enumerate(dummy_cars):
    car.max_speed = DUMMY_CAR_ALTERNATE_SPEED if i % 2 == 0 else DUMMY_CAR_BASE_SPEED

clock = pygame.time.Clock()
running = True
best_car = player_car[0]
visual = None  # Start with visualizer disabled

# Load brain data
try:
    with open(BEST_BRAIN_FILE, "r") as f:
        brain_data = json.load(f)

    for i, car in enumerate(player_car):
        car.brain = NeuralNetwork.from_dict(brain_data)
        if i != 0:
            car.sensor.draw_sensor = False  # Disable sensors for all but the first car
            NeuralNetwork.mutate(car.brain, 0.1)
except FileNotFoundError:
    print("best_brain.json not found, cars will have random brains")

# Performance optimization variables
frame_count = 0
show_visualizer = SHOW_VISUALIZER
auto_save_counter = 0

while running:
    dt = clock.tick(FPS) / 1000.0
    frame_count += 1

    for event in pygame.event.get():
        # print(f"Event: {event}")
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_p:
                if best_car.brain:
                    with open("best_brain.json", "w") as f:
                        json.dump(best_car.brain.to_dict(), f, indent=2)
                    print("Best brain saved!")
            if event.key == pygame.K_v:  # Toggle visualizer
                show_visualizer = not show_visualizer
                if show_visualizer and not visual:
                    visual = NeuralNetworkVisualizer(best_car.brain)
                print(f"Visualizer {'ON' if show_visualizer else 'OFF'}")
            if event.key == pygame.K_r:  # Reset simulation
                for car in player_car:
                    car.damage = False
                    car.pos.y = 500
                for car in dummy_cars:
                    car.damage = False

    screen.fill((10, 10, 20))

    # Remove damaged cars completely (major performance boost)
    player_car = [car for car in player_car if not car.damage]
    dummy_cars = [car for car in dummy_cars if not car.damage]

    # Early exit if no cars left
    if not player_car:
        # Reset or end simulation
        print("All cars destroyed!")
        # running = False
        continue

    # Update best car selection
    if player_car:
        best_car = min(player_car, key=lambda c: c.pos.y)
        best_car.sensor.draw_sensor = True

        # Update metrics
        metrics.update(player_car, PLAYER_CAR_COUNT)

        camera_y = best_car.pos.y - SCREEN_HEIGHT * CAMERA_Y_OFFSET
        camera_x = best_car.pos.x - SCREEN_WIDTH / 2

        road.update(camera_y, SCREEN_HEIGHT)

    # Draw road
    road.draw(screen, pygame, camera_x, camera_y)

    # Only show visualizer if enabled and every few frames
    if show_visualizer and visual and frame_count % 1 == 0:
        visual.network = best_car.brain
        visual.draw(screen)

    # Optimized car updates
    should_update_ai = frame_count % AI_UPDATE_INTERVAL == 0
    should_update_sensors = frame_count % SENSOR_UPDATE_INTERVAL == 0

    # Update dummy cars (simpler logic)
    # for car in dummy_cars:
    #     car.update()
    #     car.draw(screen, road.borders, dummy_cars, camera_x, camera_y)
    #     check_collision(car, dummy_cars)

    # Update player cars with optimized AI processing
    for car in player_car + dummy_cars:
        # Always update movement
        if car.controltype == 'AI':
            # Only update AI decisions periodically
            if should_update_ai:
                if car.sensor and should_update_sensors:
                    # Limit sensor range for better performance
                    original_length = car.sensor.raylength
                    car.sensor.raylength = min(100, original_length)  # Reduced from 100

                    # Update sensor with limited traffic (only nearby cars)
                    nearby_traffic = [c for c in dummy_cars if abs(c.pos.y - car.pos.y) < 300]
                    car.sensor.update(screen, road.borders, nearby_traffic, camera_x, camera_y)

                    # Restore original sensor length
                    car.sensor.raylength = original_length

                    # Process AI
                    if car.brain and car.sensor.readings:
                        offset = [0 if s is None else 1-s['offset'] for s in car.sensor.readings]
                        output = car.brain.feedforward(offset)
                        car.controls.forward = output[0]
                        car.controls.left = output[1]
                        car.controls.right = output[2]
                        car.controls.backward = output[3]

        car.update()
        car.draw(screen, road.borders, dummy_cars, camera_x, camera_y)
        check_collision(car, dummy_cars)
    button.update(pygame.mouse.get_pos(), pygame.mouse.get_pressed()[0])
    button.draw(screen)

    # Draw metrics on screen
    font = pygame.font.Font(None, 24)
    metrics_texts = metrics.get_display_text()
    for idx, text in enumerate(metrics_texts):
        text_surface = font.render(text, True, (255, 255, 255))
        screen.blit(text_surface, (10, 70 + idx * 25))

    # Performance logging
    if ENABLE_PERFORMANCE_LOGGING and frame_count % PERFORMANCE_LOG_INTERVAL == 0:
        metrics.print_summary()

    # Auto-save best brain
    if ENABLE_AUTO_SAVE:
        auto_save_counter += 1
        if auto_save_counter >= AUTO_SAVE_INTERVAL and player_car:
            best_brain_car = min(player_car, key=lambda c: c.pos.y)
            if best_brain_car.brain:
                with open(BEST_BRAIN_FILE, "w") as f:
                    json.dump(best_brain_car.brain.to_dict(), f, indent=2)
                print(f"Auto-saved best brain at generation {metrics.generation}")
            auto_save_counter = 0

    pygame.display.flip()

pygame.quit()