import pygame
import pygame_gui

class BasePage:
    def __init__(self, manager: pygame_gui.UIManager, window: pygame.Surface,
                 window_size: tuple[int, int], background: pygame.Surface):
        self.manager = manager
        self.window = window
        self.window_size = window_size
        self.background = background
        self.elements: list[pygame_gui.core.interfaces.ui_element_interface.IUIElement] = []
        self.visible = True

    def add(self, *widgets):
        for w in widgets:
            self.elements.append(w)

    def show(self):
        for e in self.elements:
            e.show()
        self.visible = True

    def hide(self):
        for e in self.elements:
            e.hide()
        self.visible = False

    def draw(self):
        self.window.blit(self.background, (0, 0))
        self.manager.draw_ui(self.window)

    def handle_event(self, event):
        return None
