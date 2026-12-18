import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterator

from enum import Enum
from enum import auto
from enum import unique

from ffc.common import SolutionBase
from ffc.common import ffc_samples
from ffc.common import to_blocks

TEST = """\
>>>^>>v<^<^>>>>v<^^>vv>^<^^^^^<^<vv>^^^>

3,0
5,1
5,0
3,2
7,1
6,1
7,3
7,1
7,6
5,8
5,7
6,6
7,9
"""

Output1 = int
Output2 = int
Output3 = int
Cell = tuple[int, int]

MOVES = {"^": (0, 1), ">": (1, 0), "v": (0, -1), "<": (-1, 0)}


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        xy, sushi = self.iters(inputs, Mode.PART_1)
        ans, nxt = 0, next(sushi)
        for x, y in xy:
            if (x, y) == nxt:
                ans, nxt = ans + 1, next(sushi)
        return ans

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        xy, sushi = self.iters(inputs, Mode.PART_2)
        snake = [(0, 0)]
        nxt = next(sushi)
        for x, y in xy:
            if (x, y) in snake[:-1]:
                break
            snake.insert(0, (x, y))
            if (x, y) == nxt:
                nxt = next(sushi)
            else:
                snake.pop(-1)
        return len(snake)

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        xy, sushi = self.iters(inputs, Mode.PART_3)
        cnt, snake = 0, [(0, 0)]
        nxt = next(sushi, None)
        for x, y in xy:
            bonk = next(
                (i for i, c in enumerate(snake[:-1]) if c == (x, y)), None
            )
            if bonk is not None:
                cnt += 1
                snake = snake[:bonk]
            snake.insert(0, (x, y))
            if (x, y) == nxt:
                nxt = next(sushi, None)
            else:
                snake.pop(-1)
        return cnt * len(snake)

    def iters(
        self, inputs: tuple[str, ...], mode: Mode
    ) -> tuple[Iterator[Cell], Iterator[Cell]]:
        block_0, sushis = to_blocks(inputs)
        ms = block_0[0]
        ms = ms if mode in (Mode.PART_2, Mode.PART_3) else ms[: len(ms) // 2]

        def xy() -> Iterator[Cell]:
            x, y = 0, 0
            for ch in ms:
                x, y = x + MOVES[ch][0], y + MOVES[ch][1]
                yield (x, y)

        return xy(), (
            (int(a[0]), int(a[1])) for a in (s.split(",") for s in sushis)
        )

    @ffc_samples(
        (
            ("part_1", TEST, 7),
            ("part_2", TEST, 7),
            ("part_3", TEST, 18),
        )
    )
    def samples(self) -> None:
        pass


@unique
class Mode(Enum):
    PART_1 = auto()
    PART_2 = auto()
    PART_3 = auto()


solution = Solution(2026, 7)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
