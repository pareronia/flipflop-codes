import itertools
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Iterable
    from collections.abc import Iterator

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
3,3
9,9
6,6
"""

Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def distances(
        self,
        inputs: tuple[str, ...],
        sort: bool = False,  # noqa:FBT001,FBT002
    ) -> Iterator[tuple[int, int]]:
        def get_points() -> Iterable[tuple[int, int]]:
            points = (
                (int(x), int(y))
                for x, y in (line.split(",") for line in inputs)
            )
            return sorted(points, key=sum) if sort else points

        for p1, p2 in itertools.pairwise(((0, 0), *get_points())):
            yield abs(p1[0] - p2[0]), abs(p1[1] - p2[1])

    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return sum(dx + dy for dx, dy in self.distances(inputs))

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return sum(max(dx, dy) for dx, dy in self.distances(inputs))

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return sum(max(dx, dy) for dx, dy in self.distances(inputs, sort=True))

    @ffc_samples(
        (
            ("part_1", TEST, 24),
            ("part_2", TEST, 12),
            ("part_3", TEST, 9),
        )
    )
    def samples(self) -> None:
        pass


solution = Solution(2025, 4)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
