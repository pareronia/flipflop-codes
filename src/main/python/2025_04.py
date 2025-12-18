import sys

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
3,3
9,9
6,6
"""

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        ans = 0
        prev = (0, 0)
        for line in inputs:
            x, y = (int(sp) for sp in line.split(","))
            ans += abs(prev[0] - x) + abs(prev[1] - y)
            prev = (x, y)
        return ans

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        ans = 0
        prev = (0, 0)
        for line in inputs:
            x, y = (int(sp) for sp in line.split(","))
            ans += max(abs(prev[0] - x), abs(prev[1] - y))
            prev = (x, y)
        return ans

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        p = sorted(
            (
                (int(x), int(y))
                for x, y in (line.split(",") for line in inputs)
            ),
            key=lambda pp: pp[0] + pp[1],
        )
        ans = 0
        prev = (0, 0)
        for pp in p:
            ans += max(abs(prev[0] - pp[0]), abs(prev[1] - pp[1]))
            prev = pp
        return ans

    @ffc_samples(
        (
            ("part_1", TEST, 24),
            ("part_2", TEST, 12),
            ("part_3", TEST, 9),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2025, 4)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
