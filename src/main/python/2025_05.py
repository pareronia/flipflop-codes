import sys
from collections import defaultdict

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = "ABccksiPiBAksP"

Output1 = int
Output2 = str
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        d = defaultdict[str, list[int]](list)
        for i, ch in enumerate(inputs[0]):
            d[ch].append(i)
        i = 0
        ans = 0
        while i < len(inputs[0]):
            first, second = d[inputs[0][i]]
            ans += second - first
            i = 1 + (second if i == first else first)
        return ans

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        d = defaultdict[str, list[int]](list)
        for i, ch in enumerate(inputs[0]):
            d[ch].append(i)
        i = 0
        seen = set[str]()
        while i < len(inputs[0]):
            first, second = d[inputs[0][i]]
            seen.add(inputs[0][i])
            i = 1 + (second if i == first else first)
        ans = ""
        for ch in inputs[0]:
            if ch not in seen and ch not in ans:
                ans += ch
        return ans

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        d = defaultdict[str, list[int]](list)
        for i, ch in enumerate(inputs[0]):
            d[ch].append(i)
        i = 0
        ans = 0
        while i < len(inputs[0]):
            first, second = d[inputs[0][i]]
            ans += (1 if inputs[0][i].islower() else -1) * (second - first)
            i = 1 + (second if i == first else first)
        return ans

    @ffc_samples(
        (
            ("part_1", TEST, 38),
            ("part_2", TEST, "Bc"),
            ("part_3", TEST, -6),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2025, 5)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
