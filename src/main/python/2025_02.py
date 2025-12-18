import sys
from functools import cache

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST1 = "^v^v^v^v^v"
TEST2 = "^^^v^^^^vvvvvvv"
TEST3 = "^^^^^"
TEST4 = "^^^^^^^^^^^^vvvvvvvvv^"

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        h, hi = 0, 0
        for ch in inputs[0]:
            match ch:
                case "^":
                    h += 1
                    hi = max(hi, h)
                case "v":
                    h -= 1
        return hi

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        h, up, dn, hi = 0, 1, 1, 0
        for ch in inputs[0]:
            match ch:
                case "^":
                    h += up
                    hi = max(hi, h)
                    up += 1
                    dn = 1
                case "v":
                    h -= dn
                    dn += 1
                    up = 1
        return hi

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        @cache
        def fib(n: int) -> int:
            if n == 0:
                return 0
            if n <= 2:
                return 1
            return fib(n - 1) + fib(n - 2)

        h, hi = 0, 0
        prev = inputs[0][0]
        cnt = 1
        for ch in inputs[0][1:]:
            if ch == prev:
                cnt += 1
            else:
                h += (-1 if prev == "v" else 1) * fib(cnt)
                hi = max(hi, h)
                cnt = 1
                prev = ch
        h += (-1 if ch == "v" else 1) * fib(cnt)
        return max(hi, h)

    @ffc_samples(
        (
            ("part_1", TEST1, 1),
            ("part_1", TEST2, 6),
            ("part_2", TEST3, 15),
            ("part_2", TEST2, 15),
            ("part_3", TEST3, 5),
            ("part_3", TEST2, 4),
            ("part_3", TEST4, 144),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2025, 2)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
