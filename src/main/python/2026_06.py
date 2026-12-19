import math
import sys
from collections import deque
from dataclasses import dataclass
from enum import Enum
from enum import auto
from enum import unique
from typing import Self

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST = """\
;&%,&/<.%~&|-!-;-+`.
=#######:@#=*3333,%!
@*+;|.|####.!3,33A&^
-<a|*!~#`!#~`3*-3|/;
S##########*@/!`-|`-
,,|@:#./,@#,,@B=@!%@
<3C!*#`~=*#;./333*.@
%3@&/#*:`~#^|/+3<!&=
|33*><:b###<<c333*~|
<&&@/:!|``:/:&:&&`,&
"""


Output1 = int
Output2 = int
Output3 = int


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        return self.solve(inputs, Mode.PART_1)

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return self.solve(inputs, Mode.PART_2)

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return self.solve(inputs, Mode.PART_3)

    def solve(self, inputs: tuple[str, ...], mode: Mode) -> int:
        machine = Machine.from_input(inputs)
        machine.run(mode)
        b = "".join(
            "1" if state == State.HIGH else "0" if state == State.LOW else ""
            for state in (
                machine.lights[(r, c)].state for r, c in sorted(machine.lights)
            )
        )
        return int(b, 2)

    @ffc_samples(
        (
            ("part_1", TEST, 4),
            ("part_2", TEST, 1195),
            ("part_3", TEST, 148),
        )
    )
    def samples(self) -> None:
        pass


@unique
class Mode(Enum):
    PART_1 = auto()
    PART_2 = auto()
    PART_3 = auto()


@unique
class Rotation(Enum):
    CW = auto()
    CCW = auto()
    OFF = auto()

    def inverse(self) -> Self:
        assert self != Rotation.OFF
        return Rotation.CW if self == Rotation.CCW else Rotation.CCW


MOVES = {(-1, 0), (0, 1), (1, 0), (0, -1)}
Cell = tuple[int, int]


@unique
class State(Enum):
    HIGH = auto()
    LOW = auto()
    OFF = auto()


@dataclass(unsafe_hash=True)
class Gear:
    name: str
    rotation: Rotation = Rotation.OFF


@dataclass
class Light:
    state: State


@dataclass
class Bluetooth:
    rcvr: Cell


@dataclass
class Machine:
    start: Cell
    gears: dict[Cell, Gear]
    lights: dict[Cell, Light]
    bluetooths: dict[Cell, Bluetooth]

    @classmethod
    def from_input(cls, inputs: tuple[str, ...]) -> Self:
        gears = dict[Cell, Gear]()
        lights = dict[Cell, Light]()
        sndrs = dict[str, Cell]()
        rcvrs = dict[str, Cell]()
        for r in range(len(inputs)):
            for c in range(len(inputs[r])):
                ch = inputs[r][c]
                match ch:
                    case "*":
                        lights[(r, c)] = Light(State.OFF)
                    case "#" | "3":
                        gears[(r, c)] = Gear(ch)
                    case str(x) if x.isalpha() and x.islower():
                        sndrs[ch] = (r, c)
                    case str(x) if x.isalpha() and x.isupper():
                        if ch == "S":
                            start = (r, c)
                        else:
                            rcvrs[ch] = (r, c)
                        gears[(r, c)] = Gear(ch)
        bluetooths = {
            cell: Bluetooth(rcvrs[ch.upper()]) for ch, cell in sndrs.items()
        }
        return cls(start, gears, lights, bluetooths)

    def check_prime(self, rcvr: Cell) -> bool:
        cnt = 0
        q = deque[Cell]({rcvr})
        seen = {rcvr}
        while len(q) != 0:
            r, c = q.popleft()
            if self.gears[(r, c)].name == "3":
                cnt += 1
            for dr, dc in MOVES:
                rr, cc = r + dr, c + dc
                if (rr, cc) in self.gears and (rr, cc) not in seen:
                    seen.add((rr, cc))
                    q.append((rr, cc))
        return is_prime(cnt)

    def run(self, mode: Mode) -> None:
        self.gears[self.start].rotation = Rotation.CCW
        q = deque[Cell]({self.start})
        seen = {self.start}
        while len(q) != 0:
            r, c = q.popleft()
            rotation = self.gears[(r, c)].rotation
            assert rotation != Rotation.OFF
            for dr, dc in MOVES:
                rr, cc = r + dr, c + dc
                if (rr, cc) in self.gears and (rr, cc) not in seen:
                    self.gears[(rr, cc)].rotation = rotation.inverse()
                    seen.add((rr, cc))
                    q.append((rr, cc))
                if mode == Mode.PART_1:
                    continue
                if (rr, cc) in self.bluetooths:
                    rb, cb = self.bluetooths[(rr, cc)].rcvr
                    if mode == Mode.PART_3 and self.check_prime((rb, cb)):
                        continue
                    self.gears[(rb, cb)].rotation = rotation
                    seen.add((rb, cb))
                    q.append((rb, cb))
        for r, c in self.lights:
            grs = {
                g
                for g in self.gears
                for dr, dc in MOVES
                if g == (r + dr, c + dc)
            }
            if any(self.gears[g].rotation == Rotation.CW for g in grs):
                self.lights[(r, c)].state = State.HIGH
            if any(self.gears[g].rotation == Rotation.CCW for g in grs):
                self.lights[(r, c)].state = State.LOW


def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    return all(n % i != 0 for i in range(3, math.isqrt(n) + 1, 2))


solution = Solution(2026, 6)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
