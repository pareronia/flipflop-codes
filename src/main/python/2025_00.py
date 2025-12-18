import sys
from collections import Counter

from ffc.common import SolutionBase

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> int:
        return sum(int(line) for line in inputs)

    def part_2(self, inputs: tuple[str, ...]) -> int:
        return int(sum(int(line) for line in inputs) / len(inputs) + 0.5)

    def part_3(self, inputs: tuple[str, ...]) -> int:
        cnt_nums, cnt_digits = Counter[str](), Counter[str]()
        for line in inputs:
            cnt_nums[line] += 1
            cnt_digits.update(ch for ch in line)
        return int(
            cnt_nums.most_common()[0][0] + cnt_digits.most_common()[-1][0]
        )

    def samples(self) -> None:
        pass


solution = Solution(2025, 0)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
