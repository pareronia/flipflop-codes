import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterator

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
>>>>vvv>vv
>^>>>>>>>v
>>^<>vvv>v
^^^>>vv>^v
^<<<v>vv>v
^<>^<>v>v<
>^^<<<<<vv
^^^<^v<<>v
^v<^<<vvvv
^<^<<<<<<<
"""

Output1 = int
Output2 = int
Output3 = int
Grid = list[list[str]]

MOVES = {"^": (-1, 0), ">": (0, 1), "v": (1, 0), "<": (0, -1)}
RIGHT_TURNS = {"^": ">", ">": "v", "v": "<", "<": "^"}


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return self.solve([list(line) for line in inputs])

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return max(
            self.solve(grid)
            for grid in self.replace([list(line) for line in inputs])
        )

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return max(
            self.solve(grid, turns=3)
            for grid in self.replace([list(line) for line in inputs])
        )

    def solve(self, grid: Grid, turns: int | None = None) -> int:
        seen = set[tuple[int, int]]()
        r, c = 0, 0
        while True:
            if (r, c) in seen:
                if turns is not None and not (
                    turns == 0
                    or r == 0
                    or r == len(grid) - 1
                    or c == 0
                    or c == len(grid[r]) - 1
                ):
                    seen.add((r, c))
                    dr, dc = MOVES[RIGHT_TURNS[grid[r][c]]]
                    r, c = r + dr, c + dc
                    turns -= 1
                else:
                    break
            else:
                seen.add((r, c))
                dr, dc = MOVES[grid[r][c]]
                r, c = r + dr, c + dc
        return len(seen)

    def replace(self, grid: Grid) -> Iterator[Grid]:
        for r in range(1, len(grid) - 1):
            for c in range(1, len(grid[r]) - 1):
                for d in MOVES:
                    if d != grid[r][c]:
                        prev = grid[r][c]
                        grid[r][c] = d
                        yield grid
                        grid[r][c] = prev

    @ffc_samples(
        (
            ("part_1", TEST, 45),
            ("part_2", TEST, 49),
            ("part_3", TEST, 66),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2026, 5)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
