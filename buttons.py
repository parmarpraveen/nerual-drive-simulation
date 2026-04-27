
import pygame

class Button:
    def __init__(self, rect,text, on_click=None):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = pygame.font.Font(None, 24)
        self.bg_color = (100, 100, 100)
        self.hover_color = "grey"
        self.text_color = "white"
        self.border_radius = 8
        self.on_click = on_click

        self.is_hovered = False
        self.was_clicked = False

        self.text_surface = self.font.render(self.text, True, self.text_color)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)

    def draw(self, surface):
        color = self.hover_color if self.is_hovered else self.bg_color
        pygame.draw.rect(surface, color, self.rect, border_radius=self.border_radius)
        surface.blit(self.text_surface, self.text_rect)

    def update(self, mouse_pos, mouse_down):
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        clicked = False

        if self.is_hovered and mouse_down and not self.was_clicked:
            clicked = True
            if self.on_click:
                self.on_click()  # 🔁 Callback happens here

        self.was_clicked = mouse_down
        return clicked
