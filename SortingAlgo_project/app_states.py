import random
import geometry
import pygame
from ui import Dropdown, Button, Slider
import os
import sys


pygame.init()
pygame.font.init()

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS

    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class MenuState:
    def __init__(self, config):
        self.config = config
        self.FONT = pygame.font.SysFont(None, 36)

        self.algo_dd = Dropdown(
            260, 150, 200, 35,
            ["Bubble Sort", "Insertion Sort", "Selection Sort", "Shell Sort", "Merge Sort", "Quick Sort", "Heap Sort", "Radix Sort"]
        )

        self.speed_dd = Dropdown(
            260, 220, 200, 35,
            ["30", "60", "120", "240", "360", "540"]
        )

        self.size_slider = Slider(
            x= 260,
            y= 305,
            w= 200,
            min_val=10,
            max_val=300,
            value=self.config["size"]
        )


        self.start_btn = Button(150, 500, 200, 40, "Start")

        self.logo = None


    def handle_input(self, event):
        if self.algo_dd.handle_event(event):
            return

        if self.speed_dd.handle_event(event):
            return
        
        if self.size_slider.handle_event(event):
            return

        if self.start_btn.handle_event(event):
            return "start"

        self.config["algorithm"] = self.algo_dd.options[self.algo_dd.selected]
        self.config["fps"] = int(self.speed_dd.options[self.speed_dd.selected])
        self.config["size"] = self.size_slider.value
        
        return None
        
    def start_sorting(self, width, height, margins):
        numbers = list(range(1, self.config["size"] + 1))
        random.shuffle(numbers)

        geom = geometry.compute_geometry(
            width, height, len(numbers),
            *margins
        )

        return numbers, geom
    
    def draw(self, win):
        BLACK = (0, 0, 0)
        WHITE = (255, 255, 255)
        BG_MAIN   = (18, 18, 18)
        BG_PANEL  = (30, 30, 30)
        BG_HOVER  = (48, 48, 48)
        ACCENT    = (100, 180, 255)
        TEXT_MAIN = (230, 230, 230)
        TEXT_DIM  = (160, 160, 160)

        win.fill(BG_MAIN)

        panel = pygame.Rect(560, 180, 420, 360)
        # panel.center = win.get_rect().center
        pygame.draw.rect(win, BG_PANEL, panel, border_radius=12)

        title = self.FONT.render("Sort it Out", True, (240, 240, 240))
        win.blit(title, (panel.centerx - 65, panel.centery - 140))

        algo_lbl = self.FONT.render("Algorithm", True, (180, 180, 180))
        win.blit(algo_lbl, (50, 155))

        speed_lbl = self.FONT.render("Steps per second", True, (180, 180, 180))
        win.blit(speed_lbl, (50, 225))

        size_lbl = self.FONT.render(f"Input Size: {self.config['size']}", True, (180, 180, 180))
        win.blit(size_lbl, (50, 295))

        self.algo_dd.draw(win)
        self.speed_dd.draw(win)
        self.size_slider.draw(win)

        self.algo_dd.draw_options(win)
        self.speed_dd.draw_options(win)
        
        self.start_btn.draw(win)

        if self.logo is None:
            self.logo = pygame.image.load(resource_path("assets/algo_logo.png"))
            self.logo = pygame.transform.smoothscale(self.logo, (280, 240))
 

        logo_rect = self.logo.get_rect()
        logo_rect.centerx = panel.centerx
        logo_rect.centery = panel.centery + 40
        win.blit(self.logo, logo_rect)
        pygame.display.update()


class SortingState:
    def __init__(self, algorithm):
        self.algorithm = algorithm
        self.paused = False
        self.FONT = pygame.font.SysFont(None, 36)

    def toggle_pause(self):
        self.paused = not self.paused

    def reset(self, numbers):
        random.shuffle(numbers)
        self.algorithm.reset()
        self.paused = False
        self.FONT = pygame.font.SysFont(None, 36)

    def update(self, numbers):
        if not self.paused and not self.algorithm.done:
            self.algorithm.step(numbers)

    def draw(self, win, numbers, geom, font):
        BLACK = (0, 0, 0)
        WHITE = (255, 255, 255)
        GREEN = (0, 255, 0)
        RED = (255, 0, 0)

        win.fill((BLACK))

        for idx, value in enumerate(numbers):
            color = WHITE
            if idx in getattr(self.algorithm, "active", []):
                color = GREEN
        
            x = geom["left_offset"] + idx * geom["pillar_width"]
            h = int(value * geom["length_multiplier"])
            y = (win.get_height() - 10) - h

            pygame.draw.rect(
                win,
                color,
                (x, y, geom["pillar_width"] - 1, h)
            )

        text = self.FONT.render(f"Steps: {self.algorithm.steps}", True, WHITE)
        win.blit(text, (20, 20))

        if self.paused and not self.algorithm.done:
            p = self.FONT.render("PAUSED", True, RED)
            win.blit(p, (win.get_width() // 2 - 50, 20))

        pygame.display.update()