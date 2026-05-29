from grid_renderers.renderer import Renderer


class ConsoleRenderer(Renderer):

    def __str__(self):
        return "ConsoleRenderer"

    @staticmethod
    def display(board):
        grid = board.to_grid()
        output = ""
        for row in grid:
            row_str = ""
            for col in row:
                row_str += str(col)
            output += row_str + "\n"
        print(output)

    @staticmethod
    def finish():
        pass
