from grid_renderers.renderer import Renderer


class ConsoleRenderer(Renderer):

    def __str__(self):
        return "ConsoleRenderer"

    @staticmethod
    def start():
        print("Starting...")

    @staticmethod
    def display(board):
        print(board)

    @staticmethod
    def finish():
        print("Finished")
