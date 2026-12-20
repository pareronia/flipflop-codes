import sys
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterator

from collections import deque
from enum import Enum
from enum import auto
from enum import unique

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST1 = """\
###########
#S#.#...#.#
#.#.#.###.#
#.#.......#
#.#.#.#####
#...#.#..E#
###.#.#.###
#...#.#...#
#.###.#.#.#
#.#.....#.#
###########
"""
TEST2 = """\
#######
#S....#
#####.#
#E#.#.#
#.###.#
#.....#
#######
"""

Output1 = int
Output2 = int
Output3 = int
Cell = tuple[int, int]


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return self.solve(inputs, Mode.PART_1)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return self.solve(inputs, Mode.PART_2)

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return self.solve(inputs, Mode.PART_3)

    def solve(self, inputs: tuple[str, ...], mode: Mode) -> Output1:
        grid = Grid(inputs)
        start = State(grid.get_start(), False)  # noqa:FBT003
        q = deque[tuple[State, int]]({(start, 0)})
        seen = dict[State, int]()
        best = sys.maxsize
        while len(q) != 0:
            state, dist = q.popleft()
            if state in seen and seen[state] <= dist:
                continue
            seen[state] = dist
            if grid[state.cell] == "E":
                best = min(best, dist)
                continue
            for nxt, cost in grid.adjacent(state, mode):
                q.append((nxt, dist + cost))
        return best

    @ffc_samples(
        (
            ("part_1", TEST1, 24),
            ("part_2", TEST1, 10),
            ("part_3", TEST2, 9),
            ("part_3", TEST1, 19),
        )
    )
    def samples(self) -> None:
        pass


MOVES = {(-1, 0), (0, 1), (1, 0), (0, -1)}


@dataclass(frozen=True)
class Portal:
    entrance: Cell
    exit: Cell


@dataclass(frozen=True)
class State:
    cell: Cell
    next_to_portal: bool


@dataclass
class Grid:
    grid: tuple[str, ...]
    h: int
    w: int

    def __init__(self, grid: tuple[str, ...]) -> None:
        self.grid = grid
        self.h, self.w = len(grid), len(grid[0])

    def __getitem__(self, cell: Cell) -> str:
        return self.grid[cell[0]][cell[1]]

    def get_start(self) -> Cell:
        return next(
            (r, c)
            for r in range(self.h)
            for c in range(self.w)
            if self[(r, c)] == "S"
        )

    def adjacent(
        self, state: State, mode: Mode
    ) -> Iterator[tuple[State, int]]:

        def teleport(start: Cell, move: tuple[int, int]) -> Cell | None:
            cell, dr, dc = start, *move
            while True:
                nxt = (cell[0] + dr, cell[1] + dc)
                if self[nxt] == "#":
                    return cell if cell != start else None
                cell = nxt
            raise AssertionError

        r, c, next_to_portal = *state.cell, state.next_to_portal
        for dr, dc in MOVES:
            rr, cc = r + dr, c + dc
            if 0 <= rr < self.h and 0 <= cc < self.w and self[(rr, cc)] != "#":
                yield State((rr, cc), False), 1  # noqa:FBT003
        if mode == Mode.PART_3 and not next_to_portal:
            if any(
                self[(r + dr, c + dc)] == "#"
                for dr, dc in MOVES
                if 0 <= r + dr < self.h and 0 <= c + dc < self.w
            ):
                yield State((r, c), True), 1  # noqa:FBT003
        elif mode == Mode.PART_2 or (mode == Mode.PART_3 and next_to_portal):
            for t in [
                t
                for t in [teleport((r, c), move) for move in MOVES]
                if t is not None
            ]:
                yield State(t, True), (2 if mode == Mode.PART_3 else 1)  # noqa:FBT003


@unique
class Mode(Enum):
    PART_1 = auto()
    PART_2 = auto()
    PART_3 = auto()


solution = Solution(2026, 9)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
