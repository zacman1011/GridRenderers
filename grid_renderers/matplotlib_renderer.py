import matplotlib
import numpy as np

matplotlib.use("Qt5Agg")

import matplotlib.pyplot as plt

from grid_renderers.renderer import Renderer


class MatplotlibRenderer(Renderer):
    def __init__(self):
        plt.ion()
        self.fig, self.ax = plt.subplots()
        self.im = None

        self.fig.show()
        self.fig.canvas.draw()
        self.fig.canvas.flush_events()

    def __str__(self):
        return "MatPlotLibRenderer"

    def display(self, board):
        grid = np.array(board.to_grid())

        if self.im is None:
            self.im = self.ax.imshow(grid, cmap="viridis")
            self.ax.set_xticks([])
            self.ax.set_yticks([])
        else:
            self.im.set_data(grid)

        plt.draw()
        plt.pause(0.1)

    @staticmethod
    def finish():
        plt.ioff()
        plt.show()
