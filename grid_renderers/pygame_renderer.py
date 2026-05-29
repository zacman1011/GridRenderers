import pygame

from grid_renderers.renderer import Renderer


class PygameRenderer(Renderer):
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Mars Rover")
        self.clock = pygame.time.Clock()
        self.running = True

    def __str__(self):
        return "PyGameRenderer"

    def display(self, board):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

        grid = board.to_grid(as_tricolour=True)
        grid_width = len(grid)
        grid_height = len(grid[0])

        cell_size = self._cell_size(grid_width, grid_height)

        width = grid_width * cell_size
        height = grid_height * cell_size
        screen = pygame.display.set_mode((width, height))

        screen.fill((0, 0, 0))

        for y, row in enumerate(grid):
            for x, colour in enumerate(row):
                rect = pygame.Rect(
                    x * cell_size,
                    y * cell_size,
                    cell_size,
                    cell_size
                )
                pygame.draw.rect(screen, colour, rect)

        pygame.display.flip()
        self.clock.tick(10)  # FPS limit

    @staticmethod
    def _cell_size(grid_width, grid_height) -> int:
        size = max(grid_width, grid_height)
        if size < 20:
            return 100
        elif size < 50:
            return 50
        elif size < 100:
            return 20
        else:
            return 10

    def finish(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            self.clock.tick(10)
        pygame.quit()
