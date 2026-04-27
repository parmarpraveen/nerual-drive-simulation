"""
Configuration file for NeuralDrive project.
Centralized settings for easy tuning and reproducibility.
"""

# ============== DISPLAY ==============
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 650
FPS = 60
SHOW_VISUALIZER = False  # Toggle with 'V' key

# ============== ROAD ==============
ROAD_CENTER_X = 150
ROAD_WIDTH = 100
ROAD_LANES = 2
ROAD_SEGMENT_LENGTH = 40
ROAD_VISIBLE_BUFFER = 1500
ROAD_CURVE_MAX = 0.08

# ============== PLAYER CARS (AI) ==============
PLAYER_CAR_COUNT = 10
PLAYER_CAR_WIDTH = 30
PLAYER_CAR_HEIGHT = 50
PLAYER_CAR_COLOR = (20, 255, 20)  # Green
PLAYER_CAR_ACCELERATION = 0.1
PLAYER_CAR_FRICTION = 0.05
PLAYER_CAR_MAX_SPEED = 4
PLAYER_CAR_TURN_SPEED = 1.5
PLAYER_CAR_START_Y = 500

# ============== DUMMY CARS ==============
DUMMY_CAR_COUNT = 20
DUMMY_CAR_WIDTH = 30
DUMMY_CAR_HEIGHT = 50
DUMMY_CAR_COLOR = (0, 0, 255)  # Blue
DUMMY_CAR_BASE_SPEED = 2
DUMMY_CAR_ALTERNATE_SPEED = 3  # Every other dummy car

# ============== NEURAL NETWORK ==============
SENSOR_RAY_COUNT = 5
NEURAL_NET_HIDDEN_LAYERS = 6
NEURAL_NET_OUTPUT_NEURONS = 4
MUTATION_RATE = 0.1

# ============== OPTIMIZATION ==============
AI_UPDATE_INTERVAL = 1  # Update AI every N frames
SENSOR_UPDATE_INTERVAL = 1  # Update sensors every N frames
SENSOR_MAX_RANGE = 100  # Limit sensor range for performance
COLLISION_CHECK_RANGE = 300  # Only check nearby traffic

# ============== CAMERA ==============
CAMERA_Y_OFFSET = 0.7  # Fraction of screen height to offset from top
CAMERA_FOLLOW_SMOOTHNESS = 1.0  # 1.0 = instant, lower = smoother

# ============== PERFORMANCE ==============
ENABLE_PERFORMANCE_LOGGING = True
PERFORMANCE_LOG_INTERVAL = 60  # Log every N frames (60 = 1 sec at 60 FPS)

# ============== SAVE/LOAD ==============
BEST_BRAIN_FILE = "best_brain.json"
ENABLE_AUTO_SAVE = False
AUTO_SAVE_INTERVAL = 300  # Save every N frames
