import random
import numpy as np
import pygame
import pygame_gui
import game_gui_homepage
import game_gui_gamepage
import game_gui_infopage

body = []
count = 0

class log():
    def __init__(self):
        self.body = body

    def set_body(self, body):
        self.body = body

    def judge(self, x: int, y: int):
        row = np.shape(self.body)[0]
        col = np.shape(self.body)[1]

        temp = [(x, y)]
        visited = {(x, y)}
        target = self.body[x][y]
        jud = True
        while jud:
            jud = False
            loop_temp = temp[:]

            for m, n in temp:
                for i, j in ((m - 1, n), (m + 1, n), (m, n - 1), (m, n + 1)):
                    if 0 <= i < row and 0 <= j < col and self.body[i][j] == target:
                        if (i, j) not in visited:
                            loop_temp.append((i, j))
                            visited.add((i, j))
                            jud = True
            temp = loop_temp
        return temp

    def delet(self, item: list[tuple[int, int]]):
        if len(item) < 2:
            return

        r, c = item[0]
        value = self.body[r][c]
        if value == 7:
            return

        for (i, j) in item:
            self.body[i][j] = 0

        self.body[r][c] = min(value + 1, 7)

    def drop(self):
        row = np.shape(self.body)[0]
        col = np.shape(self.body)[1]

        change = True
        while change:
            change = False
            for j in range(col):
                for i in range(row - 1, 0, -1):
                    cur = self.body[i][j]
                    above = self.body[i - 1][j]
                    if cur == 0 and above != 0:
                        self.body[i][j] = above
                        self.body[i - 1][j] = 0
                        change = True
        return self.body

    def add(self):
        row = np.shape(self.body)[0]
        col = np.shape(self.body)[1]

        for i in range(row):
            for j in range(col):
                if self.body[i][j] == 0:
                    if count < 5:
                        self.body[i][j] = random.randint(1, 3)
                    elif count < 10:
                        self.body[i][j] = random.randint(1, 4)
                    else:
                        self.body[i][j] = random.randint(1, 5)

    def end(self):
        row = np.shape(self.body)[0]
        col = np.shape(self.body)[1]
        jud = 0

        for i in range(row):
            for j in range(col):
                if len(self.judge(i, j)) != 1 and self.body[i][j] != 7:
                    jud = jud + 1

        if jud == 0:
            return "game over"


def load_background(window_size) -> pygame.Surface:
    w, h = window_size
    surf = pygame.Surface(window_size)

    bg_tile = 48
    c1, c2 = (44, 46, 50), (36, 38, 42)
    for x in range(0, w, bg_tile):
        for y in range(0, h, bg_tile):
            color = c1 if ((x // bg_tile + y // bg_tile) % 2 == 0) else c2
            pygame.draw.rect(surf, color, (x, y, bg_tile, bg_tile))
    return surf

def main():
    global count
    global body

    body = np.random.randint(1, 3, (5, 5)).astype(int)
    '''
    for i in range(5):
        for j in range(5):
            print(body[i][j], end=" ")
        print()
    '''
    L = log()
    L.set_body(body)

    pygame.init()
    WINDOW_SIZE = (900, 560)
    window = pygame.display.set_mode(WINDOW_SIZE)
    pygame.display.set_caption("Tile-matching game")
    clock = pygame.time.Clock()

    manager = pygame_gui.UIManager(WINDOW_SIZE)
    background = load_background(WINDOW_SIZE)

    manager.preload_fonts([{
        'name': 'noto_sans',
        'point_size': 14,
        'style': 'bold',
        'antialiased': True
    }])

    home_page = game_gui_homepage.GUI_homepage(manager, window, WINDOW_SIZE, background)
    game_page = game_gui_gamepage.GUI_gamepage(manager, window, WINDOW_SIZE, background)
    info_page = game_gui_infopage.GUI_info(manager, window, WINDOW_SIZE, background)

    game_page.set_board(L.body)

    page_stack = [home_page]
    if hasattr(game_page, "hide"):
        game_page.hide()
    if hasattr(info_page, "hide"):
        info_page.hide()

    game_over_dialog = None

    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            manager.process_events(event)

            current = page_stack[-1]
            action = current.handle_event(event) if hasattr(current, "handle_event") else None

            if action == "goto_game":
                if hasattr(current, "hide"):
                    current.hide()
                if hasattr(game_page, "show"):
                    game_page.show()
                page_stack.append(game_page)

            elif action == "goto_infopage":
                if hasattr(current, "hide"):
                    current.hide()
                if hasattr(info_page, "show"):
                    info_page.show()
                page_stack.append(info_page)

            elif action == "back_to_home":
                if len(page_stack) > 1:
                    popped = page_stack.pop()
                    if hasattr(popped, "hide"):
                        popped.hide()
                    if hasattr(page_stack[-1], "show"):
                        page_stack[-1].show()

            elif action == "quit":
                running = False

            elif isinstance(action, tuple) and action and action[0] == "grid_pick":
                _, x, y, val = action
                same = L.judge(x, y)
                L.delet(same)
                L.drop()
                L.add()
                count += 1
                game_page.set_board(L.body)

                '''
                print(f"\nClick on the box: ({x},{y}) value={val} -> after {count} ：")
                for i in range(5):
                    print(*L.body[i])
                '''

                if L.end() == "game over" and game_over_dialog is None:
                    game_over_dialog = pygame_gui.windows.UIConfirmationDialog(
                        rect=pygame.Rect((300, 200), (300, 200)),
                        manager=manager,
                        window_title='Game Over',
                        action_long_desc='There are no adjacent identical numbers on the chessboard.\nDo you want to restart the game?',
                        action_short_name='Restart',
                        blocking=False
                    )

            if event.type == pygame_gui.UI_BUTTON_PRESSED and hasattr(event, "ui_object_id"):
                if game_over_dialog is not None and event.ui_object_id.endswith("#confirm_button"):
                    # ==== Restart ====
                    body = np.random.randint(1, 3, (5, 5)).astype(int)
                    L.set_body(body)
                    game_page.set_board(L.body)
                    count = 0

                    game_over_dialog.kill()
                    game_over_dialog = None
                    manager.update(0)
                    window.blit(background, (0, 0))
                    if hasattr(page_stack[-1], "draw"):
                        page_stack[-1].draw()
                    else:
                        manager.draw_ui(window)
                    pygame.display.update()

                elif game_over_dialog is not None and event.ui_object_id.endswith("#cancel_button"):
                    game_over_dialog.kill()
                    game_over_dialog = None
                    running = False

        manager.update(dt)

        if hasattr(page_stack[-1], "draw"):
            page_stack[-1].draw()
        else:
            window.blit(background, (0, 0))
            manager.draw_ui(window)

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()

