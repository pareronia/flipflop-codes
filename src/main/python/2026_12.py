import itertools
import sys
from dataclasses import dataclass

from ffc.common import SolutionBase
from ffc.common import ffc_samples
from ffc.common import to_blocks

TEST1 = """\
62 121 64 51 86 85 36 31 8 113 71 72 75 101 115 44 52 78 26 80 116 98 79 17 77
110 91 10 9 55 74 107 67 93 54 81 25 58 82 56 5 89 32 14 119 48 35 109 47 21
6 69 40 92 68 18 105 66 41 90 22 30 63 57 15 28 125 76 49 65 123 20 16 99 24
108 96 53 87 60 38 73 59 94 83 100 33 111 46 4 106 124 27 104 84 88 42 1 118 12
70 37 39 112 19 7 97 11 114 95 3 120 50 2 61 117 122 102 13 45 103 29 34 23 43

82 39 88 103 71 76 108 109 104 34 49 58 85 107 121 105 67 18 77 118 30 117 26\
 29 55
6 43 23 96 100 2 47 11 37 24 4 73 120 81 60 112 106 12 92 57 1 54 16 40 31
13 17 3 111 78 56 115 102 124 33 8 122 75 61 25 89 64 20 119 46 113 87 116\
 44 53
66 38 94 91 36 93 5 45 32 62 42 69 63 28 14 72 86 74 79 9 50 84 80 35 41
10 97 21 83 70 48 90 7 125 15 52 22 51 101 99 19 68 110 114 123 27 65 95 98 59
"""

Output1 = int
Output2 = int
Output3 = int

SIZE = 5


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        game = BingoGame.from_input(inputs)
        return self.solve(game, stop_count=5)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:  # noqa:ARG002
        return 0

    def part_3(self, inputs: tuple[str, ...]) -> Output3:  # noqa:ARG002
        return 0

    def solve(self, game: BingoGame, stop_count: int) -> int:
        return game.play(stop_count)

    @ffc_samples(
        (
            ("part_1", TEST1, 49),
            ("part_2", TEST1, 63),
            ("part_3", TEST1, 0),
        )
    )
    def samples(self) -> None:
        pass


@dataclass
class Board:
    MARKED = -1

    numbers: list[list[int]]

    def __init__(self, numbers: list[str]) -> None:
        self.numbers = [
            [int(_) for _ in s.split()] for i, s in enumerate(numbers)
        ]

    def mark(self, number: int) -> None:
        for row in self.numbers:
            for i, c in enumerate(row):
                if c == number:
                    row[i] = Board.MARKED

    def wins(self) -> int:
        return sum(
            all(val == Board.MARKED for val in rcd)
            for rcd in itertools.chain(
                (row for row in self.numbers),
                (
                    [self.numbers[row][col] for row in range(SIZE)]
                    for col in range(SIZE)
                ),
                [[self.numbers[SIZE - 1 - i][i] for i in range(SIZE)]],
                [[self.numbers[i][i] for i in range(SIZE)]],
            )
        )


@dataclass
class Bingo:
    draw: int
    board: Board


@dataclass
class BingoGame:
    draws: list[int]
    boards: list[Board]

    @classmethod
    def from_input(cls, inputs: tuple[str, ...]) -> BingoGame:
        blocks = to_blocks(inputs)
        draws = [int(_) for _ in " ".join(blocks[0]).split()]
        boards = []
        for i in range(len(blocks[1])):
            sp = blocks[1][i].split()
            board = Board(
                [
                    " ".join(sp[j : j + SIZE])
                    for j in range(0, SIZE * SIZE, SIZE)
                ]
            )
            boards.append(board)
        return BingoGame(draws, boards)

    def play(self, stop_count: int) -> int:
        for draw in self.draws:
            for b in self.boards:
                b.mark(draw)
            winners = sum(b.wins() for b in self.boards)
            if winners >= stop_count:
                return draw
        raise RuntimeError


solution = Solution(2026, 12)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
