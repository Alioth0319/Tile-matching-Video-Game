import pygame
import pygame_gui
from game_gui_basepage import BasePage

class GUI_info(BasePage):
    def __init__(self, manager, window, window_size, background):
        super().__init__(manager, window, window_size, background)
        self._build_ui()

    def _build_ui(self):
        info_text = pygame_gui.elements.UITextBox(
            html_text="<b>Game rules: </b><br><br>"
                      "1. Click on two or more adjacent identical squares to eliminate them.<br>"
                      "2. The clicked square will be upgraded to the corresponding level, with the maximum level being 7.<br>"
                      "3. Press 'Back' to return to the home page.",
            relative_rect=pygame.Rect(150, 150, 600, 200),
            manager=self.manager
        )
        back_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(165, 450, 120, 36),
            text="Back",
            manager=self.manager
        )
        quit_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(615, 450, 120, 36),
            text="Exit",
            manager=self.manager
        )
        self.add(info_text, back_button, quit_button)
        self.info_text = info_text
        self.back_button = back_button
        self.quit_button = quit_button

    def handle_event(self, event):
        if event.type == pygame.USEREVENT and event.user_type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.back_button:
                return "back_to_home"
            if event.ui_element == self.quit_button:
                return "quit"
        return None