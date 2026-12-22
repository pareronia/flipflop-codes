import sys
from dataclasses import dataclass
from enum import Enum
from enum import auto
from enum import unique

from ffc.common import SolutionBase
from ffc.common import ffc_samples

TEST1 = """\
banenanena
banenananenana
banenanananenanana
banananenanenananenananana
banananenananananenanananenanananana
bananenananananane
"""
TEST2 = """\
banenane
banenananananananananananena
banenanananananananananananananananananananananananananananananananananenana
banenanananananananananananananenanana
banenananananananananananananananananananananananananananananananananananananananenananana
banananenenananane
bananananenenanane
banananananenenanananane
bananananananenenane
banananananananane
banananananananane
bananananananane
banananananananena
banananananananenana
banananananananenanana
banananananananenananana
"""
TEST3 = """\
banenanane
banananananenenena
banananananenanenanenana
banananananenananenananenanana
banananenanananenanananenananana
banananenananananenananananenanananana
banananenanananananenanananananenananananana
banananenananananananenananananananenanananananana
banananenanananananananenanananananananenananananananana
banananenananananananananenananananananananenanananananananana
banananenanananananananananenanananananananananenananananananananana
"""
TEST4 = """\
banenane
banananananananananenananananananana
banenanena
be
banenanenana
banananananananananenanana
benana
banenanenanana
banananananananananena
benanana
banenanenananana
banananananananananenana
benananananananananana
banenanenanananana
bananananananananane
benananananananananananana
banenanenananananana
benanananananananana
banenanenanananananana
benananananananana
banenanenananananananana
banananananananananenananananananananana
bena
banenanenanananananananana
"""
TEST5 = """\
banenananenana
banenananananananananananenanananananananananananananana
be
banananenanenananena
banananananananenanana
bananananananananenananana
bananananananananenanananananananananananananana
banananananananananananenananananananananananananananane
"""
TEST6 = """\
banenananananananananananananananananananananena
benanana
bananananananananena
banenananananananananananananananenana
benananana
bananananananananenana
banenananananananananananenanana
bena
bananananananananenanana
banananenenane
banananenananene
banananananananananananenanananena
banananananananananananenananenananana
banananananananananananenanenanana
banenanena
bananananananananane
banene
be
bananananananananena
bananananananane
bananananananananananenane
"""
TEST7 = """\
banenanena
banenanananananananananananananananenanana
be
banananenenanenana
bananenane
bananenananena
bananananananananenanana
banananananananananananenananane
banenena
banenenana
"""

Output1 = int
Output2 = int
Output3 = int

MOD = 65536


class Solution(SolutionBase[Output1, Output2, Output3]):
    def part_1(self, inputs: tuple[str, ...]) -> Output1:
        program = Program()
        program.run(Mode.PART_1, *self.parse(inputs))
        return program.registers[0]

    def part_2(self, inputs: tuple[str, ...]) -> Output2:
        return Program().run(Mode.PART_2, *self.parse(inputs))

    def part_3(self, inputs: tuple[str, ...]) -> Output3:
        return Program().run(Mode.PART_3, *self.parse(inputs))

    def parse(
        self, inputs: tuple[str, ...]
    ) -> tuple[list[Instruction], dict[int, int]]:
        idx, inss = 0, []
        labels = dict[int, int]()
        for line in inputs:
            if line.startswith("ba"):
                inss.append(Instruction.from_str(line))
                idx += 1
            else:
                labels[line[2:].count("na")] = idx
        return inss, labels

    @ffc_samples(
        (
            ("part_1", TEST1, 6),
            ("part_1", TEST2, 3),
            ("part_1", TEST3, 2),
            ("part_1", TEST4, 1),
            ("part_1", TEST5, 0),
            ("part_1", TEST6, 44802),
            ("part_1", TEST7, 610),
            ("part_1", TEST4, 1),
        )
    )
    def samples(self) -> None:
        pass


@dataclass
class Program:
    def run(  # noqa:C901
        self,
        mode: Mode,
        instructions: list[Instruction],
        labels: dict[int, int],
    ) -> int:
        def is_loop() -> bool:
            ip, cnt = 0, 0
            while ip < len(instructions):
                ip = instructions[ip].execute(ip, self.registers, labels)
                cnt += 1
                if cnt > 5_000_000:
                    return True
            return False

        match mode:
            case Mode.PART_1:
                self.registers = [0] * 16
                ip = 0
                while ip < len(instructions):
                    ip = instructions[ip].execute(ip, self.registers, labels)
                return -1
            case Mode.PART_2:
                ans = 0
                for i in range(100):
                    print(i, end="\r")
                    self.registers = [i] + [0] * 15
                    if is_loop():
                        ans += 1
                return ans
            case Mode.PART_3:
                ans = 0
                for i in range(16):
                    for j in range(16):
                        print(i * 16 + j, end="\r")
                        self.registers = [i, j] + [0] * 14
                        if is_loop():
                            ans += 1
                return ans * (65536 // 16)


@unique
class InstructionType(Enum):
    SET = auto()
    CPY = auto()
    ADD = auto()
    SUB = auto()
    MUL = auto()
    MOD = auto()
    INC = auto()
    DEC = auto()
    JMP = auto()
    JI0 = auto()
    JN0 = auto()


@dataclass
class Instruction:
    type: InstructionType
    args: tuple[int, ...]

    @classmethod
    def create(
        cls, i_type: InstructionType, sp: list[str], cnt: int
    ) -> Instruction:
        return cls(
            i_type,
            tuple(sp[i + 1].count("na") for i in range(cnt)),
        )

    @classmethod
    def from_str(cls, string: str) -> Instruction:  # noqa:C901,PLR0911
        sp = string.split("ne")
        match sp[0][2:].count("na"):
            case 0:
                return Instruction.create(InstructionType.SET, sp, 2)
            case 1:
                return Instruction.create(InstructionType.CPY, sp, 2)
            case 2:
                return Instruction.create(InstructionType.ADD, sp, 3)
            case 3:
                return Instruction.create(InstructionType.SUB, sp, 3)
            case 4:
                return Instruction.create(InstructionType.MUL, sp, 3)
            case 5:
                return Instruction.create(InstructionType.MOD, sp, 3)
            case 6:
                return Instruction.create(InstructionType.INC, sp, 1)
            case 7:
                return Instruction.create(InstructionType.DEC, sp, 1)
            case 8:
                return Instruction.create(InstructionType.JMP, sp, 1)
            case 9:
                return Instruction.create(InstructionType.JI0, sp, 2)
            case 10:
                return Instruction.create(InstructionType.JN0, sp, 2)
            case _:
                raise ValueError

    def execute(  # noqa:C901,PLR0911,PLR0912
        self, ip: int, registers: list[int], labels: dict[int, int]
    ) -> int:
        def mod(val: int) -> int:
            return (val + MOD) % MOD

        match self.type:
            case InstructionType.SET:
                registers[self.args[1]] = self.args[0]
                return ip + 1
            case InstructionType.CPY:
                registers[self.args[1]] = registers[self.args[0]]
                return ip + 1
            case InstructionType.ADD:
                registers[self.args[2]] = mod(
                    registers[self.args[0]] + registers[self.args[1]]
                )
                return ip + 1
            case InstructionType.SUB:
                registers[self.args[2]] = mod(
                    registers[self.args[0]] - registers[self.args[1]]
                )
                return ip + 1
            case InstructionType.MUL:
                registers[self.args[2]] = mod(
                    registers[self.args[0]] * registers[self.args[1]]
                )
                return ip + 1
            case InstructionType.MOD:
                val = registers[self.args[1]]
                if val != 0:
                    registers[self.args[2]] = mod(
                        registers[self.args[0]] % val
                    )
                else:
                    registers[self.args[2]] = 0
                return ip + 1
            case InstructionType.INC:
                registers[self.args[0]] = mod(registers[self.args[0]] + 1)
                return ip + 1
            case InstructionType.DEC:
                registers[self.args[0]] = mod(registers[self.args[0]] - 1)
                return ip + 1
            case InstructionType.JMP:
                return labels[self.args[0]]
            case InstructionType.JI0:
                if registers[self.args[0]] == 0:
                    return labels[self.args[1]]
                return ip + 1
            case InstructionType.JN0:
                if registers[self.args[0]] != 0:
                    return labels[self.args[1]]
                return ip + 1
            case _:
                raise ValueError


@unique
class Mode(Enum):
    PART_1 = auto()
    PART_2 = auto()
    PART_3 = auto()


solution = Solution(2026, 10)


def main() -> None:
    solution.run(sys.argv)


if __name__ == "__main__":
    main()
