from click.decorators import R
class SquareGrid:
    content: list[list]

    @property
    def size(self):
        return len(self)

    def __len__(self):
        return len(self.content)

    def set(self, content: list[list]):
        self.content = content

    def cell(self, y: int, x: int):
        return self.content[y][x]

class Coord:
    x: int
    y: int
    size: int | None

    def __init__(self, x: int | tuple[int, int] = 0, y: int = 0, size: int | None = None):
        if isinstance(x, tuple):
            self.x = x[0]
            self.y = x[1]
        else:
            self.x = x
            self.y = y
        self.size = size

    def __repr__(self):
        return f"{{{self.x};{self.y}}}"

    def flip_horizontal(self):
        if self.size is None:
            raise ValueError("Referentiel size needs to be known.")
        return Coord(
            y=self.y,
            x=self.size - 1 - self.x,
            size = self.size,
        )

    def flip_vertical(self):
        if self.size is None:
            raise ValueError("Referentiel size needs to be known.")
        return Coord(
            x=self.x,
            y=self.size - 1 - self.y,
            size=self.size,
        )

    def rotate(self):
        if self.size is None:
            raise ValueError("Referentiel size needs to be known.")
        return Coord(self.x, self.size - 1 - self.y, self.size) 

    def middle_point(self, extremity: Coord):
        x = self.x - ((self.x - extremity.x)/2)
        y = self.y - ((self.y - extremity.y)/2)

        i_x = int(x)
        i_y = int(y)
        if x != i_x or y != i_y:
            raise ValueError("Non integral coordinate")
        return Coord(i_x, i_y)

    def translate(self, by: Coord) -> Coord:
        return Coord(
            self.x + by.x,
            self.y + by.y
        )

