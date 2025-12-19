import sys
from collections import Counter

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
10,20,30
20,10,30
30,20,10
10,50,10
50,10,50
10,20,30
"""

Output1 = str
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return Counter[str](inputs).most_common()[0][0]

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return sum(
            not (r == g or r == b or g == b) and g > r and g > b  # noqa:PLR1714,SIM109
            for r, g, b in (
                (int(sp) for sp in line.split(",")) for line in inputs
            )
        )

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        def value(r: int, g: int, b: int) -> int:
            if r == g or r == b or g == b:  # noqa:PLR1714,SIM109
                return 10
            if r > g and r > b:
                return 5
            if g > r and g > b:
                return 2
            if b > r and b > g:
                return 4
            raise ValueError

        return sum(
            value(r, g, b)
            for r, g, b in (
                (int(sp) for sp in line.split(",")) for line in inputs
            )
        )

    @ffc_samples(
        (
            ("part_1", TEST, "10,20,30"),
            ("part_2", TEST, 0),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2025, 3)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
