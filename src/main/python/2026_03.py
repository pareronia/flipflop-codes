import re
import sys
from enum import Enum
from enum import auto
from enum import unique

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
aaaaa111
Ks3SDblu
eowcdredkcasdblu
de333333
7dedlblu
o3klll
8ebluered
DkoGreenD7
green037
"""

Output1 = str
Output2 = str
Output3 = int

PATTERN = re.compile("(.)\\1{2,}")
ALL_CHARS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return max(inputs, key=Strength.RULES_1.calculate)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return max(inputs, key=Strength.RULES_2.calculate)

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return max(
            sum(
                Strength.RULES_2.calculate(password + ch)
                for password in inputs
            )
            for ch in ALL_CHARS
        )

    @ffc_samples(
        (
            ("part_1", TEST, "DkoGreenD7"),
            ("part_2", TEST, "de333333"),
            ("part_3", TEST, 1453),
        )
    )
    def samples(self) -> None:
        pass


@unique
class Strength(Enum):
    RULES_1 = auto()
    RULES_2 = auto()

    def calculate(self, password: str) -> int:
        return len(password) * self.rules(password)

    def rules(self, password: str) -> int:
        match self:
            case Strength.RULES_1:
                return self.rules_1(password)
            case Strength.RULES_2:
                return self.rules_2(password)

    def rules_1(self, password: str) -> int:
        return (
            (1 if any(ch.islower() for ch in password) else 0)
            + (1 if any(ch.isupper() for ch in password) else 0)
            + (1 if any(ch.isnumeric() for ch in password) else 0)
        )

    def rules_2(self, password: str) -> int:
        return (
            3
            if "red" in password or "green" in password or "blue" in password
            else 1
        ) * (
            Strength.RULES_1.rules(password)
            + (
                7
                if "7" in password
                and not any(ch.isnumeric() and ch != "7" for ch in password)
                else 0
            )
            + pow(
                max(
                    (
                        match.span()[1] - match.span()[0]
                        for match in PATTERN.finditer(password)
                    ),
                    default=0,
                ),
                2,
            )
        )


solution = Solution(2026, 3)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
