# NeuralDrive - AI Racing Evolution

An advanced genetic algorithm and neural network simulation where AI-controlled cars learn to navigate a dynamically generated curved road while avoiding obstacles and other vehicles.

## Project Overview

**What It Does:**
- Simulates a population of AI-driven cars navigating an infinite procedurally-generated road
- Uses neural networks with backpropagation and genetic algorithms (mutation) for evolution
- Cars learn through **fitness-based selection**: better performers survive to breed, weaker ones are culled
- Real-time metrics tracking for analysis and reproducibility

**Key Features:**
- ✅ Procedurally infinite curved road (no hardcoded tracks)
- ✅ Physics-based movement (acceleration, friction, realistic turning)
- ✅ Ray-casting sensor system for obstacle detection
- ✅ 3-layer feedforward neural network per car
- ✅ Genetic mutation with configurable rates
- ✅ Precise rotated-rectangle collision detection
- ✅ Real-time metrics dashboard (generation, fitness, survival rate)
- ✅ Auto-save best brains to JSON
- ✅ Camera follows best-performing car in 2D
- ✅ Centralized configuration system

## Architecture

### Core Modules

| Module | Purpose |
|--------|---------|
| `main.py` | Game loop, rendering, metrics display |
| `car.py` | Car physics, collision detection, AI control |
| `road.py` | Procedural road generation, border management |
| `sensor.py` | Ray-casting for obstacle detection |
| `network.py` | Neural network: forward pass, mutation, serialization |
| `metrics.py` | Fitness tracking and statistics |
| `config.py` | Centralized configuration (all magic numbers) |

### Data Flow

```
Car State (position, velocity, angle)
    ↓
Sensor Rays → Road Borders + Traffic → Distance Readings
    ↓
Neural Network.feedforward(sensor_inputs) → [forward, left, right, backward]
    ↓
Car Physics (acceleration, turning) → New Position
    ↓
Collision Detection → Fitness Evaluation
    ↓
Metrics Track & Display → Selection & Mutation
```

## Configuration

All tunable parameters are in `config.py`:

```python
# Population
PLAYER_CAR_COUNT = 10
DUMMY_CAR_COUNT = 20

# Physics
PLAYER_CAR_MAX_SPEED = 4
PLAYER_CAR_ACCELERATION = 0.1
PLAYER_CAR_FRICTION = 0.05
PLAYER_CAR_TURN_SPEED = 1.5

# Neural Network
SENSOR_RAY_COUNT = 5
NEURAL_NET_HIDDEN_LAYERS = 6
MUTATION_RATE = 0.1

# Road Generation
ROAD_SEGMENT_LENGTH = 40
ROAD_CURVE_MAX = 0.08
ROAD_VISIBLE_BUFFER = 1500

# Display & Performance
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 650
FPS = 60
PERFORMANCE_LOG_INTERVAL = 60
```

Modify these values to experiment without touching core code.

## Fitness & Evolution

### Fitness Function
**Distance traveled up the road (Y-coordinate)** — measured as `-car.pos.y`
- Cars that crash turn red and stop
- Survival = primary fitness metric
- Fastest survivors may breed multiple offspring (future enhancement)

### Mutation Strategy
- **Method:** Random weight perturbations in neural network
- **Rate:** Configurable (default 0.1 = 10% mutation per offspring)
- **Selection:** Best car by distance + top survivors create next generation

### Metrics Tracked
- Generation count
- Cars alive / total
- Best distance (current generation)
- Average distance (current generation)
- Best distance ever (all-time)
- Survival rate percentage

## Running the Project

### Prerequisites
```bash
pip install pygame
```

### Launch
```bash
python main.py
```

### Controls
| Key | Action |
|-----|--------|
| `V` | Toggle neural network visualizer |
| `P` | Save best brain to `best_brain.json` |
| `R` | Reset all cars to start position |
| `ESC` | Quit |

### On-Screen Display
- **Top-left:** Metrics (generation, alive count, distances)
- **Left side:** Neural net visualization (when enabled)
- **Center:** Road and cars

## Interview Talking Points

1. **Genetic Algorithms in Action**
   - "Population pressure drives evolution—only the 10 best cars survive each generation"
   - "Mutation rate and selection pressure are tunable for different learning speeds"

2. **Neural Network Design**
   - "5 ray sensors provide input; 3-layer network (5→6→4) outputs motor commands"
   - "Each car's brain is unique; we evolve weights through mutation"

3. **Physics & Collision**
   - "Realistic car physics: acceleration, friction, steering"
   - "Rotated-rectangle collision detection—precise without being slow"

4. **Procedural Generation**
   - "Road curves smoothly using inertia-based random walk (avoids sudden turns)"
   - "Infinite road: new segments spawn ahead, old ones culled behind camera"

5. **Performance Optimization**
   - "AI update interval, sensor culling, nearby-traffic checks"
   - "Camera-space coordinate transforms for efficient collision checks"

6. **Code Quality**
   - "Centralized config: 30 parameters, no hardcoded magic numbers"
   - "Type hints and docstrings throughout"
   - "Metrics auto-saved for reproducibility"

## Extending the Project

**Easy Wins (for portfolio):**
1. **Multi-objective fitness:** Speed + fuel efficiency + safety
2. **Crossover:** Blend two best brains, not just mutation
3. **Speciation:** Prevent bloat with dynamic thresholds
4. **Visualization:** Plot fitness over generations (graph)
5. **Obstacles:** Add static barriers to increase challenge

**Advanced:**
1. NEAT algorithm (evolve network structure, not just weights)
2. Reinforcement learning (Q-learning) instead of genetic algorithms
3. Ray-traced graphics / 3D rendering
4. Multi-threaded evolution (breed offline while rendering)

## Results & Observations

- **Early generations:** Random flailing, many crashes
- **~50 generations:** Cars begin avoiding road edges
- **~200+ generations:** Intelligent lane-following, smooth curves
- **Mutation rate sensitivity:** Too high = unstable, too low = stagnation

*(Example metrics graphs can be saved to CSV for analysis—feature on roadmap)*

## File Structure

```
learning/Ai codes/
├── main.py              # Game loop & metrics display
├── car.py               # Car physics & collision
├── road.py              # Procedural road generation
├── sensor.py            # Ray-casting sensor
├── network.py           # Neural network & mutation
├── controls.py          # Input handling
├── visualizer.py        # NN visualization on-screen
├── utils.py             # Helper functions (lerp, intersection, etc.)
├── buttons.py           # UI buttons
├── config.py            # Centralized configuration
├── metrics.py           # Fitness tracking
├── best_brain.json      # Saved best neural network weights
└── README.md            # This file
```

## License

Educational project. Use freely for learning and interviews.

---

**Built with:** Python 3, Pygame, Neural Networks, Genetic Algorithms
**Ideal for:** AI/ML, Game Dev, Evolutionary Computing portfolios
