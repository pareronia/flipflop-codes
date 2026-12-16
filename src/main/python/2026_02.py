import sys
from collections import defaultdict

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
><>><<>><<<>>>>><><><><><>>>>>
"""

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        r, d = 0, defaultdict[int, int](int)
        for ch in inputs[0]:
            r = (r + (1 if ch == ">" else -1)) % 100
            d[r] += 1
        hottest = max(d, key=lambda k: d[k])
        return (hottest + 1) * d[hottest]

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        r, w, sz, ans = 0, 0, len(inputs[0]), 0
        for i in range(sz):
            r = (r + (1 if inputs[0][i] == ">" else -1)) % 100
            w = (w + (1 if inputs[0][sz - 1 - i] == ">" else -1)) % 100
            if r == w:
                ans += 1
        return ans

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        r, sz, d = 0, len(inputs[0]), defaultdict[int, int](int)
        wall = list(range(100))
        for i in range(sz):
            r = (r + (1 if inputs[0][i] == ">" else -1)) % 100
            c = -1 if inputs[0][sz - 1 - i] == ">" else 1
            wall = wall[c:] + wall[:c]
            d[wall[r]] += 1
        hottest = max(d, key=lambda k: d[k])
        return (hottest + 1) * d[hottest]

    @ffc_samples(
        (
            ("part_1", TEST, 12),
            ("part_2", TEST, 3),
            ("part_3", TEST, 1358),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2026, 2)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
