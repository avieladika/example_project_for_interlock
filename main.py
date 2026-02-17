class KnightTour5x5:
    ROWS = 5
    COLS = 5
    LETTERS = ["A", "B", "C", "D", "E"]
    NUMBERS = ["1", "2", "3", "4", "5"]

    # Same priority order as in your C code:
    # {-2,+1}, {-1,+2}, {+1,+2}, {+2,+1}, {+2,-1}, {+1,-2}, {-1,-2}, {-2,-1}
    KNIGHT_MOVES = [
        (-2, +1),  # Up-Up-Right
        (-1, +2),  # Right-Right-Up
        (+1, +2),  # Right-Right-Down
        (+2, +1),  # Down-Down-Right
        (+2, -1),  # Down-Down-Left
        (+1, -2),  # Left-Left-Down
        (-1, -2),  # Left-Left-Up
        (-2, -1),  # Up-Up-Left
    ]

    @classmethod
    def _is_valid_input(cls, s: str) -> bool:
        return (
            len(s) == 2
            and s[0] in cls.LETTERS
            and s[1] in cls.NUMBERS
        )

    @classmethod
    def _pos_to_indices(cls, pos: str) -> tuple[int, int]:
        # pos like "A1" -> (row=0, col=0)
        col = ord(pos[0]) - ord("A")
        row = ord(pos[1]) - ord("1")
        return row, col

    @classmethod
    def _indices_to_pos(cls, row: int, col: int) -> str:
        return f"{chr(ord('A') + col)}{chr(ord('1') + row)}"

    @classmethod
    def _valid_moves_from(cls, row: int, col: int) -> list[tuple[int, int]]:
        moves = []
        for dc, dr in cls.KNIGHT_MOVES:
            nr = row + dr
            nc = col + dc
            if 0 <= nr < cls.ROWS and 0 <= nc < cls.COLS:
                moves.append((nr, nc))
        return moves

    @classmethod
    def find_tour(cls, start_pos: str) -> list[str] | None:
        """
        Returns a list of positions like ["A1","B3",...] covering all 25 squares,
        or None if no tour exists from that start.
        """
        start_row, start_col = cls._pos_to_indices(start_pos)

        visited = [[False] * cls.COLS for _ in range(cls.ROWS)]
        path: list[tuple[int, int]] = []

        def dfs(r: int, c: int) -> bool:
            visited[r][c] = True
            path.append((r, c))

            if len(path) == cls.ROWS * cls.COLS:
                return True

            for nr, nc in cls._valid_moves_from(r, c):
                if not visited[nr][nc]:
                    if dfs(nr, nc):
                        return True

            # backtrack
            path.pop()
            visited[r][c] = False
            return False

        if dfs(start_row, start_col):
            return [cls._indices_to_pos(r, c) for (r, c) in path]

        return None

    @classmethod
    def display_tour(cls, tour: list[str]) -> None:
        """
        Prints the same style matrix as your C display():
          header numbers 1..5
          rows labeled A..E (like in your printMatt)
        """
        # Build matrix of step numbers (0 if not visited)
        mat = [[0] * cls.COLS for _ in range(cls.ROWS)]
        for step, pos in enumerate(tour, start=1):
            r, c = cls._pos_to_indices(pos)
            mat[c][r] = step  # to mimic your C indexing style in printMatt (letters index first)

        # Print header
        for i in range(1, 6):
            print(f" {i}   ", end="")
        print()

        # Print rows
        for i in range(cls.ROWS):
            for j in range(cls.COLS):
                if j == 0:
                    print(f"|{cls.LETTERS[i]}| ", end="")
                print(f"{mat[i][j]}| ", end="")
            print()

    @classmethod
    def run(cls) -> None:
        # Mimic your C input behavior: read a line, validate strict 2 chars
        s = input().strip()

        if not cls._is_valid_input(s):
            print("Invalid input")
            return

        tour = cls.find_tour(s)
        if tour is None:
            print("No knight's tour")
        else:
            cls.display_tour(tour)


if __name__ == "__main__":
    KnightTour5x5.run()
