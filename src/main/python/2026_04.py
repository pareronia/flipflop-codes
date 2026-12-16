import itertools
import sys

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
 \\|/
 -@-
 /|\\
  |-o
o-|
o-|
  |-o
  |
o-|
  |-o
  |-o
o-|
o-|
  |
o-|
o-|
  |
o-|
  |-o
#####
"""

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return self.solve_1(inputs, cut=400)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return sum(
            first != second
            for first, second in itertools.pairwise(
                line
                for line in inputs[3:-1][::-1]
                if line.startswith("o") or line.endswith("o")
            )
        )

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        lines = [
            line
            for line in inputs[3:-1][::-1]
            if line.startswith("o") or line.endswith("o")
        ]
        dropped = set[int]()

        def count(dropped: set[int]) -> int:
            drop = {
                j1
                for ((j1, first), (j2, second)) in itertools.pairwise(
                    (j, line)
                    for j, line in enumerate(lines)
                    if j not in dropped
                )
                if first != second
            }
            dropped |= drop
            return len(drop)

        return sum(count(dropped) > 0 for _ in range(len(lines)))

    def solve_1(self, inputs: tuple[str, ...], cut: int) -> int:
        return sum(
            line.startswith("o") or line.endswith("o")
            for line in inputs[: len(inputs) - 1 - cut]
        )

    def sample_1(self, inputs: tuple[str, ...]) -> Output1:
        return self.solve_1(inputs, cut=8)

    @ffc_samples(
        (
            ("sample_1", TEST, 7),
            ("part_2", TEST, 6),
            ("part_3", TEST, 5),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2026, 4)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
