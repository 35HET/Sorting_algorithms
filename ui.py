import pygame


class Dropdown:
    def __init__(self, x, y, w, h, options, selected=0):
        self.rect = pygame.Rect(x, y, w, h)
        self.options = options
        self.selected = selected
        self.open = False
        self.hovered = False
        self.hovered_option = None 
        self.font = pygame.font.SysFont(None, 28)

    def handle_event(self, event):

        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
            self.hovered_option = None

            if self.open:
                for i, r in enumerate(self.option_rects()):
                    if r.collidepoint(event.pos):
                        self.hovered_option = i
                        break

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if self.open:
                for i, r in enumerate(self.option_rects()):
                    if r.collidepoint(event.pos):
                        self.selected = i
                        self.open = False 
                        return True
                    
                if not self.rect.collidepoint(event.pos) or self.rect.collidepoint(event.pos):
                    self.open = False
                    return True
                        
            elif self.rect.collidepoint(event.pos):
                self.open = not self.open
                return True
            
        return False

            

    def option_rects(self):
        return [
            pygame.Rect(
                self.rect.x,
                self.rect.y + (i + 1) * self.rect.height,
                self.rect.width,
                self.rect.height
            )
            for i in range(len(self.options))
        ]
    
    def draw(self, win, draw_options=True):

        BG = (40, 40, 40)
        HOVER = (60, 60, 60)
        TEXT = (230, 230, 230)
        BG_MAIN   = (18, 18, 18)
        BG_PANEL  = (32, 32, 32)
        BG_HOVER  = (48, 48, 48)
        ACCENT    = (100, 180, 255)
        TEXT_MAIN = (230, 230, 230)
        TEXT_DIM  = (160, 160, 160)
        color = BG_HOVER if self.hovered else BG_MAIN

        pygame.draw.rect(win, color, self.rect, border_radius=8)
        pygame.draw.rect(win, ACCENT if self.hovered else BG_HOVER,
                        self.rect, 2, border_radius=8)
        
        pygame.draw.polygon(
            win, TEXT_DIM,
            [
                (self.rect.right - 20, self.rect.centery - 4),
                (self.rect.right - 10, self.rect.centery - 4),
                (self.rect.right - 15, self.rect.centery + 4)
            ]
        )
        
        text = self.font.render(self.options[self.selected], True, (TEXT))
        win.blit(text, (self.rect.x + 8, self.rect.y + 8))

    def draw_options(self, win):
        if not self.open:
            self.hovered_option = None
            return
        
        BG = (40, 40, 40)
        HOVER = (60, 60, 60)
        TEXT = (230, 230, 230)

        for i, opt in enumerate(self.options):
            r = pygame.Rect(
                self.rect.x,
                self.rect.y + (i + 1) * self.rect.height,
                self.rect.width,
                self.rect.height
            )

            color = HOVER if i ==  self.hovered_option else BG
            pygame.draw.rect(win, color, r, border_radius=6)
            
            t = self.font.render(opt, True, (TEXT))
            win.blit(t, (r.x + 8, r.y + 6))

class Button:
    def __init__(self, x, y, w, h, text):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = pygame.font.SysFont(None, 28)
        self.hovered = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)

        if event.type == pygame.MOUSEBUTTONDOWN:
            return self.rect.collidepoint(event.pos)
        
        return False 
    
    def draw(self, win):
        BG_MAIN   = (18, 18, 18)
        BG_PANEL  = (32, 32, 32)
        BG_HOVER  = (48, 48, 48)
        ACCENT    = (100, 180, 255)
        TEXT_MAIN = (230, 230, 230)
        TEXT_DIM  = (160, 160, 160)

        BG = ACCENT if self.hovered else (70, 120, 200)
        TEXT = (230, 230, 230)

        pygame.draw.rect(win, BG, self.rect, border_radius=10)
        label = self.font.render(self.text, True, TEXT)
        win.blit(
            label,
            (self.rect.centerx - label.get_width() // 2,
            self.rect.centery - label.get_height() // 2)
        )

class Slider:
    def __init__(self, x, y, w, min_val, max_val, value):
        self.rect = pygame.Rect(x, y, w, 6)
        self.knob_radius = 8
        self.min = min_val
        self.max = max_val
        self.value = value
        self.dragging = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self._knob_rect().collidepoint(event.pos):
                self.dragging = True

        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION and self.dragging:
            x = max(self.rect.left, min(event.pos[0], self.rect.right))
            t = (x - self.rect.left) / self.rect.width
            raw = self.min + t * (self.max - self.min)
            self.value = round(raw / 10) * 10
            self.value = max(self.min, min(self.max, self.value))


    def _knob_rect(self):
        t = (self.value - self.min) / (self.max - self.min)
        x = self.rect.left + t * self.rect.width
        return pygame.Rect(
            x - self.knob_radius,
            self.rect.centery - self.knob_radius,
            self.knob_radius * 2,
            self.knob_radius * 2
        )

    def draw(self, win):
        pygame.draw.rect(win, (70, 70, 70), self.rect, border_radius=3)
        pygame.draw.circle(
            win, (100, 180, 255),
            self._knob_rect().center,
            self.knob_radius
        )
