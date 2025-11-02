import pygame
import pygame_gui
from game_gui_basepage import BasePage
from game_gui_gamepage import COLOR_MAP, render_board

class GUI_homepage(BasePage):
    def __init__(self, manager, window, window_size, background):
        super().__init__(manager, window, window_size, background)
        self._build_ui()

        self.title_font = pygame.font.SysFont(None, 48, bold=True)
        self.title_text = "Tile-matching Video Game"
        self.demo_cell = 55

        ww, wh = self.window_size
        self.demo_origin = ((ww - 5 * self.demo_cell) // 2, 120)
        self.demo_font = pygame.font.SysFont(None, 24, bold=False)
        self.demo_board = [
            [1, 2, 3, 4, 5],
            [2, 3, 4, 5, 6],
            [3, 4, 5, 6, 7],
            [4, 5, 6, 7, 1],
            [5, 6, 7, 1, 2],
        ]

    def _build_ui(self):
        start_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(165, 400, 120, 36),
            text="Start",
            manager=self.manager
        )
        info_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(615, 400, 120, 36),
            text="Info",
            manager=self.manager
        )
        quit_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(390, 450, 120, 36),
            text="Exit",
            manager=self.manager
        )
        self.add(start_button, info_button, quit_button)
        self.start_button = start_button
        self.info_button = info_button
        self.quit_button = quit_button

    def handle_event(self, event):
        if event.type == pygame.USEREVENT and event.user_type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.start_button:
                return "goto_game"
            if event.ui_element == self.info_button:
                return "goto_infopage"
            if event.ui_element == self.quit_button:
                return "quit"
        return None

    def draw(self):
        if self.background is not None:
            self.window.blit(self.background, (0, 0))

        title_surf = self.title_font.render(self.title_text, True, (255, 255, 255))
        title_rect = title_surf.get_rect(center=(450, 70))
        self.window.blit(title_surf, title_rect)

        render_board(
            surface=self.window,
            board=self.demo_board,
            origin_xy=self.demo_origin,
            cell=self.demo_cell,
            font=self.demo_font,
            color_map=COLOR_MAP,
            text_color=(255, 255, 255),
            border_color=(25, 25, 25),
            border_width=2,
            border_radius=6
        )

        self.manager.draw_ui(self.window)
