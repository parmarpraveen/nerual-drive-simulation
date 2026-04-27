import pygame

class NeuralNetworkVisualizer:
    def __init__(self, network, position=(500, 600), size=(600, 600)):
        self.network = network
        self.pos = position
        self.size = size

    def draw(self, screen):
        x, y = self.pos
        w, h = self.size
        level_gap = h / len(self.network.levels)

        for i, level in enumerate(self.network.levels):
            level_top = y - i * level_gap
            self.draw_level(screen, level, x, level_top, w, level_gap)

    def draw_level(self, screen, level, x, y, width, height):
        input_count = len(level.inputs)
        output_count = len(level.outputs)

        neuron_radius = 15
        if max(input_count, output_count) == 0:
            return
        neuron_gap_x = width / max(input_count, output_count)

        # Draw connections (weights)
        for i in range(input_count):
            for j in range(output_count):
                start_pos = (x + neuron_gap_x * i + neuron_radius, y - neuron_radius)
                end_pos = (x + neuron_gap_x * j + neuron_radius, y - height + neuron_radius)
                weight = level.weights[i][j]
                color = (196, 188, 33,abs(weight)) if weight > 0 else (78, 128, 207, abs(weight))
                width_line = int(min(5, max(1, abs(weight) * 5)))
                pygame.draw.line(screen, color, start_pos, end_pos, width_line)

        # Draw input neurons
        for i, val in enumerate(level.inputs):
            pos = (x + neuron_gap_x * i + neuron_radius, y - neuron_radius)
            color = (250, 255,250,val) if val > 0 else (30, 30, 30, abs(val))
            pygame.draw.circle(screen,color , pos, neuron_radius)
            self.draw_text(screen, f"{val:.2f}", pos)

        # Draw output neurons
        for j, val in enumerate(level.outputs):
            pos = (x + neuron_gap_x * j + neuron_radius, y - height + neuron_radius)
            color = (255, 255, 50,abs(val)) if val > 0 else (50, 50, 50, abs(val))
            pygame.draw.circle(screen, color, pos, neuron_radius)
            self.draw_text(screen, f"{val:.2f}", pos)

    def draw_text(self, screen, text, pos, font_size=14):
        font = pygame.font.SysFont("Arial", font_size)
        text_surf = font.render(text, True, (0, 0, 0))
        text_rect = text_surf.get_rect(center=pos)
        screen.blit(text_surf, text_rect)
