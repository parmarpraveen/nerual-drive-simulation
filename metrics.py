"""
Metrics and statistics tracking for the neural drive simulation.
Tracks fitness, survival, and evolution statistics.
"""

class MetricsTracker:
    """Tracks and displays simulation metrics for analysis and interviews."""

    def __init__(self):
        """Initialize metrics tracker."""
        self.generation = 0
        self.frame_count = 0
        self.best_distance = 0.0
        self.best_distance_ever = 0.0
        self.average_distance = 0.0
        self.cars_alive = 0
        self.cars_destroyed = 0
        self.total_cars = 0

        # History for graphs/analysis
        self.generation_history = []
        self.best_distance_history = []
        self.average_distance_history = []
        self.survival_rate_history = []

    def update(self, player_cars, initial_count):
        """
        Update metrics based on current car states.

        Args:
            player_cars: List of alive player cars
            initial_count: Initial count of cars for this generation
        """
        self.cars_alive = len(player_cars)
        self.cars_destroyed = initial_count - self.cars_alive
        self.total_cars = initial_count

        if player_cars:
            # Calculate distance as negative Y (cars move up, Y decreases)
            distances = [-car.pos.y for car in player_cars]
            self.best_distance = max(distances)
            self.average_distance = sum(distances) / len(distances)

            if self.best_distance > self.best_distance_ever:
                self.best_distance_ever = self.best_distance

    def record_generation(self):
        """Record metrics for current generation."""
        self.generation_history.append(self.generation)
        self.best_distance_history.append(self.best_distance)
        self.average_distance_history.append(self.average_distance)

        survival_rate = (self.cars_alive / self.total_cars * 100) if self.total_cars > 0 else 0
        self.survival_rate_history.append(survival_rate)
        self.generation += 1

    def get_display_text(self):
        """
        Get formatted metrics text for on-screen display.

        Returns:
            List of strings for display
        """
        survival_rate = (self.cars_alive / self.total_cars * 100) if self.total_cars > 0 else 0

        return [
            f"Generation: {self.generation}",
            f"Alive: {self.cars_alive}/{self.total_cars} ({survival_rate:.1f}%)",
            f"Best Distance: {self.best_distance:.1f}",
            f"Avg Distance: {self.average_distance:.1f}",
            f"Best Ever: {self.best_distance_ever:.1f}",
        ]

    def print_summary(self):
        """Print generation summary to console."""
        survival_rate = (self.cars_alive / self.total_cars * 100) if self.total_cars > 0 else 0
        print(f"\n--- Generation {self.generation} Summary ---")
        print(f"Cars Alive: {self.cars_alive}/{self.total_cars} ({survival_rate:.1f}%)")
        print(f"Best Distance: {self.best_distance:.1f}")
        print(f"Avg Distance: {self.average_distance:.1f}")
        print(f"Best Ever: {self.best_distance_ever:.1f}")
