import random
import time

from grid_renderers.console_renderer import ConsoleRenderer
from grid_renderers.matplotlib_renderer import MatplotlibRenderer
from grid_renderers.pygame_renderer import PygameRenderer

def run_example(renderer, board):
    for _ in range(10):
        renderer.display(board)
        board.tick()
        time.sleep(1)
    renderer.finish()

def console_example(board):
    renderer = ConsoleRenderer()
    run_example(renderer, board)

def matplotlib_example(board):
    renderer = MatplotlibRenderer()
    run_example(renderer, board)

def pygame_example(board):
    renderer = PygameRenderer()
    run_example(renderer, board)

def example_board():
    class Board:
        def __init__(self):
            self.height = 3
            self.width = 3
            self.grid = [[0,1,0],[1,1,1],[0,1,0]]

        def tick(self):
            new_grid = []
            for _ in range(3):
                row = []
                for _ in range(3):
                    row.append(random.randint(0, 1))
                new_grid.append(row)
            self.grid = new_grid

        def to_grid(self, as_tricolour=False):
            if as_tricolour:
                output = []
                for row in self.grid:
                    row_output = []
                    for val in row:
                        if val == 1:
                            row_output.append((255,255,255))
                        else:
                            row_output.append((0,0,0))
                    output.append(row_output)
                return output

            return self.grid
    return Board()

if __name__ == '__main__':
    board = example_board()
    console_example(board)
    # matplotlib_example(board)
    # pygame_example(board)

