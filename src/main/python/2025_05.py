import sys
from collections import defaultdict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterator

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = "ABccksiPiBAksP"

Output1 = int
Output2 = str
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def iterator(self, line: str) -> Iterator[tuple[str, int, int]]:
        d = defaultdict[str, list[int]](list)
        for i, ch in enumerate(line):
            d[ch].append(i)
        i = 0
        while i < len(line):
            first, second = d[line[i]]
            yield line[i], first, second
            i = 1 + (second if i == first else first)

    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return sum(
            second - first for _, first, second in self.iterator(inputs[0])
        )

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        seen = {ch for ch, _, _ in self.iterator(inputs[0])}
        ans = ""
        for ch in inputs[0]:
            if ch not in seen and ch not in ans:
                ans += ch
        return ans

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return sum(
            (1 if ch.islower() else -1) * (second - first)
            for ch, first, second in self.iterator(inputs[0])
        )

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
