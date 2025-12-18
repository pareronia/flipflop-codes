import sys

from ffc.common import SolutionBase
from ffc.common import ffc_samples

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def solve(self, inputs: tuple[str, ...], period: int, pics: int) -> int:
        birds = [
            (int(x), int(y)) for x, y in (line.split(",") for line in inputs)
        ]
        return sum(
            250 <= x * i * period % 1000 < 750
            and 250 <= y * i * period % 1000 < 750
            for i in range(pics)
            for x, y in birds
        )

    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return self.solve(inputs, 100, 2)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return self.solve(inputs, 3600, 1000)

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return self.solve(inputs, 31_556_926, 1000)

    @ffc_samples(())
    def samples(self) -> None:
        pass


solution = Solution(2025, 6)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
