import sys

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
41
87
93
104
46
102
65
105
81
36
66
46
60
65
64
64
61
73
55
69
"""

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return sum(max(0, 60 - int(line)) for line in inputs)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return sum(
            max(0, 60 - int(line)) + 5 * (max(0, int(line) - 60))
            for line in inputs
        )

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        sz = len(inputs) // 2
        return sum(
            max(0, int(inputs[i + sz]) - int(inputs[i]))
            + 5 * (max(0, int(inputs[i]) - int(inputs[i + sz])))
            for i in range(sz)
        )

    @ffc_samples(
        (
            ("part_1", TEST, 76),
            ("part_2", TEST, 1371),
            ("part_3", TEST, 1141),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2026, 1)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
