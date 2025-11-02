import pygame
import pygame_gui
from game_gui_basepage import BasePage

COLOR_MAP = {
    0: (60, 60, 60),
    1: (100, 139, 127),  # #648B7F
    2: (186, 188, 165),  # #BABCA5
    3: (232, 210, 146),  # #E8D292
    4: (221, 152, 113),  # #DD9871
    5: (205, 113, 97),   # #CD7161
    6: (175, 95, 86),    # #AF5F56
    7: (137, 77, 74),    # #894D4A
}

def render_board(surface, board, origin_xy, cell, font, *,
                 color_map=COLOR_MAP, text_color=(255, 255, 255),
                 border_color=(25, 25, 25), border_width=2, border_radius=6):

    ox, oy = origin_xy
    rows = len(board)
    cols = len(board[0]) if rows > 0 else 0
    for i in range(rows):
        for j in range(cols):
            v = int(board[i][j])
            rect = pygame.Rect(ox + j * cell, oy + i * cell, cell, cell)
            pygame.draw.rect(surface, color_map.get(v, (90, 90, 90)), rect, border_radius=border_radius)
            pygame.draw.rect(surface, border_color, rect, width=border_width, border_radius=border_radius)
            txt = font.render(str(v), True, text_color)
            surface.blit(txt, txt.get_rect(center=rect.center))

class GUI_gamepage(BasePage):
    def __init__(self, manager, window, window_size, background):
        super().__init__(manager, window, window_size, background)
        self._build_ui()

        self.board = None
        self.rows, self.cols = 5, 5
        self.cell = 55
        ww, wh = self.window_size
        grid_w = self.cols * self.cell
        self.grid_origin = ((ww - grid_w) // 2, 120)

        pygame.font.init()
        self.font = pygame.font.SysFont(None, 24, bold=False)

    def set_board(self, board):
        self.board = board

    def _build_ui(self):
        back_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(150, 450, 200, 36),
            text="Back to homepage",
            manager=self.manager
        )
        quit_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(550, 450, 200, 36),
            text="Exit",
            manager=self.manager
        )
        self.add(back_button, quit_button)
        self.back_button = back_button
        self.quit_button = quit_button

    def handle_event(self, event):
        if event.type == pygame.USEREVENT and event.user_type == pygame_gui.UI_BUTTON_PRESSED:
            if event.ui_element == self.back_button:
                return "back_to_home"
            if event.ui_element == self.quit_button:
                return "quit"

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.board is not None:
            mx, my = event.pos
            ox, oy = self.grid_origin
            if ox <= mx < ox + self.cols * self.cell and oy <= my < oy + self.rows * self.cell:
                j = (mx - ox) // self.cell
                i = (my - oy) // self.cell
                value = int(self.board[i][j])
                return ("grid_pick", i, j, value)

        return None

    def draw(self):
        self.window.blit(self.background, (0, 0))

        if self.board is not None:
            render_board(
                surface=self.window,
                board=self.board,
                origin_xy=self.grid_origin,
                cell=self.cell,
                font=self.font,
                color_map=COLOR_MAP,
                text_color=(255, 255, 255),
                border_color=(25, 25, 25),
                border_width=2,
                border_radius=6
            )

        self.manager.draw_ui(self.window)
