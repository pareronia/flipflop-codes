import itertools
import sys
from collections.abc import Iterable
from collections.abc import Sequence
from dataclasses import dataclass
from enum import Enum
from enum import auto
from enum import unique
from math import gcd
from typing import Protocol
from typing import Self
from typing import override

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
        return BingoGame.from_input(inputs, Mode.PART_1).play(stop_count=5)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return BingoGame.from_input(inputs, Mode.PART_2).play(stop_count=5)

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return BingoGame.from_input(inputs, Mode.PART_3).play(stop_count=5)

    @ffc_samples(
        (
            ("part_1", TEST, 49),
            ("part_2", TEST, 63),
        )
    )
    def samples(self) -> None:
        pass


class BingoSpace(Protocol):
    def mark(self, number: int) -> None:
        pass

    def wins(self) -> int:
        pass


@dataclass(frozen=True)
class Card(BingoSpace):
    MARKED = -1

    numbers: list[list[int]]

    @override
    def mark(self, number: int) -> None:
        for row in self.numbers:
            for i, c in enumerate(row):
                if c == number:
                    row[i] = Card.MARKED

    @override
    def wins(self) -> int:
        lines = list[Iterable[list[int]]]()
        lines.append(self.numbers)
        lines.append(
            [self.numbers[row][col] for row in range(SIZE)]
            for col in range(SIZE)
        )
        lines.append(
            [[self.numbers[SIZE - 1 - i][i] for i in range(SIZE)]],
        )
        lines.append(
            [[self.numbers[i][i] for i in range(SIZE)]],
        )
        return sum(
            all(val == Card.MARKED for val in rcd)
            for rcd in itertools.chain(*lines)
        )


@dataclass(frozen=True)
class Cube(BingoSpace):
    MARKED = -1

    numbers: list[list[list[int]]]

    @override
    def mark(self, number: int) -> None:
        for plane in self.numbers:
            for row in plane:
                for i, c in enumerate(row):
                    if c == number:
                        row[i] = Cube.MARKED

    @override
    def wins(self) -> int:
        return sum(
            all(val == Cube.MARKED for val in line)
            for line in tuple(
                tuple(self.numbers[z][y][x] for x, y, z in p)
                for p in CubeLines.lines
            )
        )


@dataclass(frozen=True)
class HyperCube(BingoSpace):
    MARKED = -1

    numbers: list[list[list[list[int]]]]

    @override
    def mark(self, number: int) -> None:
        for cube in self.numbers:
            for plane in cube:
                for row in plane:
                    for i, c in enumerate(row):
                        if c == number:
                            row[i] = HyperCube.MARKED

    @override
    def wins(self) -> int:
        return sum(
            all(val == HyperCube.MARKED for val in line)
            for line in tuple(
                tuple(self.numbers[w][z][y][x] for x, y, z, w in p)
                for p in HyperCubeLines.lines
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


class HyperCubeLines:
    lines: set[tuple[tuple[int, int, int, int], ...]]

    @classmethod
    def create(cls) -> None:
        pts = set[tuple[tuple[int, int, int, int], ...]]()
        for dx, dy, dz, dw in itertools.product(
            range(-(SIZE - 1), SIZE), repeat=4
        ):
            if (
                gcd(gcd(gcd(abs(dx), abs(dy)), abs(dz)), abs(dw)) != 1
                or dx < 0
                or (dx == 0 and dy < 0)
                or (dx == 0 and dy == 0 and dz < 0)
                or (dx == 0 and dy == 0 and dz == 0 and dw < 0)
            ):
                continue
            for x, y, z, w in itertools.product(range(SIZE), repeat=4):
                p = tuple(
                    (x + i * dx, y + i * dy, z + i * dz, w + i * dw)
                    for i in range(SIZE)
                )
                if all(all(0 <= ppp < SIZE for ppp in pp) for pp in p):
                    pts.add(p)
        HyperCubeLines.lines = pts


@dataclass(frozen=True)
class BingoGame:
    draws: list[int]
    spaces: Sequence[BingoSpace]

    @classmethod
    def from_input(cls, inputs: tuple[str, ...], mode: Mode) -> Self:
        blocks = to_blocks(inputs)
        draws = [int(_) for _ in " ".join(blocks[0]).split()]
        match mode:
            case Mode.PART_1:
                cards = [
                    Card(
                        [
                            [int(n) for n in sp[j : j + SIZE]]
                            for j in range(0, SIZE * SIZE, SIZE)
                        ]
                    )
                    for sp in (
                        blocks[1][i].split() for i in range(len(blocks[1]))
                    )
                ]
                return cls(draws, cards)
            case Mode.PART_2:
                cubes = [
                    Cube(
                        [
                            [
                                [int(n) for n in sp[j : j + SIZE]]
                                for j in range(0, SIZE * SIZE, SIZE)
                            ]
                            for sp in (
                                blocks[1][i].split()
                                for i in range(c, c + SIZE)
                            )
                        ]
                    )
                    for c in range(0, len(blocks[1]), SIZE)
                ]
                return cls(draws, cubes)
            case Mode.PART_3:
                hyper_cubes = [
                    HyperCube(
                        [
                            [
                                [
                                    [int(n) for n in sp[j : j + SIZE]]
                                    for j in range(0, SIZE * SIZE, SIZE)
                                ]
                                for sp in (
                                    blocks[1][i].split()
                                    for i in range(c, c + SIZE)
                                )
                            ]
                            for c in range(0, len(blocks[1]), SIZE)
                        ]
                    )
                ]
                return cls(draws, hyper_cubes)

    def play(self, stop_count: int) -> int:
        for draw in self.draws:
            for s in self.spaces:
                s.mark(draw)
            winners = sum(s.wins() for s in self.spaces)
            if winners >= stop_count:
                return draw
        raise RuntimeError


@unique
class Mode(Enum):
    PART_1 = auto()
    PART_2 = auto()
    PART_3 = auto()


CubeLines.create()
HyperCubeLines.create()
solution = Solution(2026, 12)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
