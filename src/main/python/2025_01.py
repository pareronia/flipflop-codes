import sys

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
banana
banenanana
bananana
bananananana
bananananana
"""

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return sum(
            line.count("ba") + line.count("na") + line.count("ne")
            for line in inputs
        )

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        ans = 0
        for line in inputs:
            cnt = line.count("ba") + line.count("na") + line.count("ne")
            if cnt % 2 == 0:
                ans += cnt
        return ans

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return sum(
            line.count("ba") + line.count("na")
            for line in inputs
            if "ne" not in line
        )

    @ffc_samples(
        (
            ("part_1", TEST, 24),
            ("part_2", TEST, 16),
            ("part_3", TEST, 19),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2025, 1)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
