import sys
from math import factorial
from math import prod

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST1 = """\
2 2
3 3
2 3
"""
TEST2 = "4 3"

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def solve(self, dimensions: tuple[int, ...]) -> int:
        return factorial(sum(d - 1 for d in dimensions)) // prod(
            factorial(d - 1) for d in dimensions
        )

    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return sum(
            self.solve((h, w))
            for h, w in (
                (int(a), int(b)) for a, b in (line.split() for line in inputs)
            )
        )

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return sum(
            self.solve((h, w, h))
            for h, w in (
                (int(a), int(b)) for a, b in (line.split() for line in inputs)
            )
        )

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return sum(
            self.solve(tuple([w] * n))
            for n, w in (
                (int(a), int(b)) for a, b in (line.split() for line in inputs)
            )
        )

    @ffc_samples(
        (
            ("part_1", TEST1, 11),
            ("part_2", TEST1, 108),
            ("part_3", TEST1, 98),
            ("part_3", TEST2, 2520),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2025, 7)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
