import pygame

from grid_renderers.renderer import Renderer


class PygameRenderer(Renderer):
    CELL_SIZE = 100  # pixels per grid cell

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

        width = grid_width * self.CELL_SIZE
        height = grid_height * self.CELL_SIZE
        screen = pygame.display.set_mode((width, height))

        screen.fill((0, 0, 0))

        for y, row in enumerate(grid):
            for x, colour in enumerate(row):
                rect = pygame.Rect(
                    x * self.CELL_SIZE,
                    y * self.CELL_SIZE,
                    self.CELL_SIZE,
                    self.CELL_SIZE
                )
                pygame.draw.rect(screen, colour, rect)

        pygame.display.flip()
        self.clock.tick(10)  # FPS limit

    def finish(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            self.clock.tick(10)
        pygame.quit()
