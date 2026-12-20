import itertools
import sys
from collections.abc import Iterable
from dataclasses import dataclass
from enum import Enum
from enum import auto
from enum import unique
from math import gcd
from typing import Self

from ffc.common import SolutionBase
from ffc.common import ffc_samples
from ffc.common import to_blocks

TEST = """\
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
        return self.solve(game, Mode.PART_1, stop_count=5)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        game = BingoGame.from_input(inputs)
        return self.solve(game, Mode.PART_2, stop_count=5)

    def part_3(self, inputs: tuple[str, ...]) -> Output3:  # noqa:ARG002
        return 0

    def solve(self, game: BingoGame, mode: Mode, stop_count: int) -> int:
        return game.play(mode, stop_count)

    @ffc_samples(
        (
            ("part_1", TEST, 49),
            ("part_2", TEST, 63),
        )
    )
    def samples(self) -> None:
        pass


@dataclass(frozen=True)
class Cube:
    MARKED = -1

    numbers: list[list[list[int]]]

    def mark(self, number: int) -> None:
        for z in range(len(self.numbers)):
            for row in self.numbers[z]:
                for i, c in enumerate(row):
                    if c == number:
                        row[i] = Cube.MARKED

    def wins(self, mode: Mode) -> int:
        size_z = len(self.numbers)
        match mode:
            case Mode.PART_1:
                fives = list[Iterable[list[int]]]()
                for z in range(size_z):
                    fives.append(self.numbers[z])
                    fives.append(
                        [
                            [self.numbers[z][row][col] for row in range(SIZE)]
                            for col in range(SIZE)
                        ]
                    )
                    fives.append(
                        [
                            [
                                self.numbers[z][SIZE - 1 - i][i]
                                for i in range(SIZE)
                            ]
                        ],
                    )
                    fives.append(
                        [[self.numbers[z][i][i] for i in range(SIZE)]],
                    )
                return sum(
                    all(val == Cube.MARKED for val in rcd)
                    for rcd in itertools.chain(*fives)
                )
            case _:
                return sum(
                    all(val == Cube.MARKED for val in line)
                    for line in tuple(
                        tuple(self.numbers[z][y][x] for x, y, z in p)
                        for p in CubeLines.lines
                    )
                )


class CubeLines:
    lines: set[tuple[tuple[int, int, int], ...]]

    @classmethod
    def create(cls) -> None:
        pts = set[tuple[tuple[int, int, int], ...]]()
        for dx, dy, dz in itertools.product(
            range(-(SIZE - 1), SIZE), repeat=3
        ):
            if (
                gcd(gcd(abs(dx), abs(dy)), abs(dz)) != 1
                or dx < 0
                or (dx == 0 and dy < 0)
                or (dx == 0 and dy == 0 and dz < 0)
            ):
                continue
            for x, y, z in itertools.product(range(SIZE), repeat=3):
                p = tuple(
                    (x + i * dx, y + i * dy, z + i * dz) for i in range(SIZE)
                )
                if all(all(0 <= ppp < SIZE for ppp in pp) for pp in p):
                    pts.add(p)
        CubeLines.lines = pts


@dataclass(frozen=True)
class BingoGame:
    draws: list[int]
    cubes: list[Cube]

    @classmethod
    def from_input(cls, inputs: tuple[str, ...]) -> Self:
        blocks = to_blocks(inputs)
        draws = [int(_) for _ in " ".join(blocks[0]).split()]
        cubes = [
            Cube(
                [
                    [
                        [int(n) for n in sp[j : j + SIZE]]
                        for j in range(0, SIZE * SIZE, SIZE)
                    ]
                    for sp in (
                        blocks[1][i].split() for i in range(c, c + SIZE)
                    )
                ]
            )
            for c in range(0, len(blocks[1]), SIZE)
        ]
        return cls(draws, cubes)

    def play(self, mode: Mode, stop_count: int) -> int:
        for draw in self.draws:
            for c in self.cubes:
                c.mark(draw)
                winners = sum(c.wins(mode) for c in self.cubes)
                if winners >= stop_count:
                    return draw
        raise RuntimeError


@unique
class Mode(Enum):
    PART_1 = auto()
    PART_2 = auto()
    PART_3 = auto()


CubeLines.create()
solution = Solution(2026, 12)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
