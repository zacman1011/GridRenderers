class Renderer:

    def __str__(self):
        return "Renderer"

    @staticmethod
    def start():
        raise NotImplementedError

    @staticmethod
    def render(_board):
        raise NotImplementedError

    @staticmethod
    def finish():
        raise NotImplementedError
