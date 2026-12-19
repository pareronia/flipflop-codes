import itertools
import sys
from collections import defaultdict
from functools import cache

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
A A C
A B C
A C B
B B A B A
B C B A
C C B B
"""

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        rules: dict[str, list[str]] = {
            a: list(b) for a, *b in (line.split() for line in inputs[::-1])
        }
        d = defaultdict[str, int](int)
        d["A"], d["B"] = 1, 1
        for _ in range(7):
            dd = defaultdict[str, int](int)
            for src in sorted(rules):
                cnt = d[src]
                dd[src] -= cnt
                for dst in rules[src]:
                    dd[dst] += cnt
            for k in dd:
                d[k] += dd[k]
        return sum(d.values())

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return self.solve(inputs, generations=7)

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return self.solve(inputs, generations=21)

    def solve(self, inputs: tuple[str, ...], generations: int) -> int:
        @cache
        def fn(f: str, s: str, generations: int) -> int:
            if generations == 0:
                return 2
            ans = 1
            nxt = f + rules[f + s if f + s in rules else s + f] + s
            for nxt_f, nxt_s in itertools.pairwise(nxt):
                ans += fn(nxt_f, nxt_s, generations - 1) - 1
            return ans

        rules: dict[str, str] = {
            a + b: "".join(c)
            for a, b, *c in (line.split() for line in inputs[::-1])
        }
        return fn("A", "B", generations)

    @ffc_samples(
        (
            ("part_1", TEST, 4102),
            ("part_2", TEST, 433),
            ("part_3", TEST, 117302657),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2026, 8)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
