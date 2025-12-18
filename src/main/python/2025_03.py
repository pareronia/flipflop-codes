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
        cnt = Counter[str](inputs)
        return cnt.most_common()[0][0]

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        red, green, blue, special = 0, 0, 0, 0
        for line in inputs:
            r, g, b = (int(sp) for sp in line.split(","))
            if r == g or r == b or g == b:  # noqa:PLR1714,SIM109
                special += 1
            elif r > g and r > b:
                red += 1
            elif g > r and g > b:
                green += 1
            elif b > r and b > g:
                blue += 1
        return green

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        ans = 0
        for line in inputs:
            r, g, b = (int(sp) for sp in line.split(","))
            if r == g or r == b or g == b:  # noqa:PLR1714,SIM109
                ans += 10
            elif r > g and r > b:
                ans += 5
            elif g > r and g > b:
                ans += 2
            elif b > r and b > g:
                ans += 4
        return ans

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
