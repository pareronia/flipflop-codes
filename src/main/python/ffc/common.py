from __future__ import annotations  # noqa:I001

import os
import time
from abc import ABC
from abc import abstractmethod
from collections.abc import Callable
from collections.abc import Iterable
from enum import Enum
from enum import unique
from typing import Any
from typing import NamedTuple
from typing import TypeVar
from typing import cast

import prettyprinter
from ffc.termcolor import colored
from prettyprinter import cpprint

from .memo import get_answer as memo_get_answer
from .memo import get_input as memo_get_input
from .memo import get_title as memo_get_title


def clog(c: Callable[[], object]) -> None:
    if __debug__:
        log(c())


def log(msg: object) -> None:
    if __debug__:
        cpprint(msg)


def to_blocks(inputs: Iterable[str]) -> tuple[tuple[str, ...], ...]:
    blocks = list[tuple[str, ...]]()
    cur = list[str]()
    for line in inputs:
        if len(line) == 0:
            blocks.append(tuple(cur))
            cur = []
        else:
            cur.append(line)
    blocks.append(tuple(cur))
    return tuple(blocks)


class Puzzle:
    def __init__(self, event: int, day: int) -> None:
        self.event = event
        self.day = day

    def get_title(self) -> str | None:
        return memo_get_title(self.event, self.day)

    def get_input(self) -> tuple[str, ...] | None:
        return memo_get_input(self.event, self.day)

    def get_answer(self, part: int) -> str | None:
        return memo_get_answer(self.event, self.day, part)


InputData = tuple[str, ...]
type OUTPUT = str | int | None


class SolutionBase[
    OUTPUT1: OUTPUT,
    OUTPUT2: OUTPUT,
    OUTPUT3: OUTPUT,
](ABC):
    @unique
    class Part(Enum):
        PART_1 = "1"
        PART_2 = "2"
        PART_3 = "3"

        def __str__(self) -> str:
            return str(self._value_)

        def int_value(self) -> int:
            return int(self._value_)

        @classmethod
        def from_str(cls, part: str) -> SolutionBase.Part:
            for v in SolutionBase.Part:
                if v._value_ == part:
                    return v
            raise ValueError

    class PartExecution(NamedTuple):
        part: SolutionBase.Part
        answer: Any = None
        duration: int = 0
        no_input: bool = False

        @property
        def duration_as_ms(self) -> float:
            return self.duration / 1_000_000

        def __repr__(self) -> str:
            if self.no_input:
                return f"Part {self.part}: == NO INPUT FOUND =="
            answer = colored(self.answer, "white", attrs=["bold"])
            if self.duration_as_ms <= 1_000:
                duration = f"{self.duration_as_ms:.3f}"
            elif self.duration_as_ms <= 5_000:
                duration = colored(f"{self.duration_as_ms:.0f}", "yellow")
            else:
                duration = colored(f"{self.duration_as_ms:.0f}", "red")
            return f"Part {self.part}: {answer}, took {duration} ms"

    def __init__(self, event: int, day: int) -> None:
        self.puzzle = Puzzle(event, day)
        self.callables = {"1": self.part_1, "2": self.part_2, "3": self.part_3}

    @abstractmethod
    def samples(self) -> None:
        pass

    @abstractmethod
    def part_1(self, input_data: InputData) -> OUTPUT1:
        pass

    @abstractmethod
    def part_2(self, input_data: InputData) -> OUTPUT2:
        pass

    @abstractmethod
    def part_3(self, input_data: InputData) -> OUTPUT3:
        pass

    def run(self, main_args: list[str]) -> None:  # noqa:ARG002
        def execute_part(
            part: SolutionBase.Part, f: Callable[[InputData], Any]
        ) -> SolutionBase.PartExecution:
            input_data = self.puzzle.get_input()
            if input_data is None:
                result = SolutionBase.PartExecution(part, no_input=True)
            else:
                start = time.time()
                answer = f(input_data)
                result = SolutionBase.PartExecution(
                    part, answer, int((time.time() - start) * 1e9)
                )
            print(result)
            return result

        def check_answer(exec_part: SolutionBase.PartExecution) -> str:
            expected = self.puzzle.get_answer(exec_part.part.int_value())
            answer = exec_part.answer
            if (
                expected is not None
                and answer is not None
                and expected != str(answer)
            ):
                return (
                    f"Part {exec_part.part}: Expected: '{expected}',"
                    f"got: '{answer}'"
                )
            return ""

        def print_header() -> None:
            header = colored(
                f"FlipFlop Codes {self.puzzle.event} Day {self.puzzle.day}",
                "yellow",
            )
            title = self.puzzle.get_title()
            title = (
                ""
                if title is None
                else colored(f": {title}", "white", attrs=["bold"])
            )
            print()
            print(header + title)
            print()

        print_header()
        if __debug__:
            prettyprinter.install_extras(include=["dataclasses"])
            self.samples()
        exec_parts = [
            execute_part(self.Part.from_str(part), self.callables[part])
            for part in ["1", "2", "3"]
        ]
        fails = [check_answer(exec_part) for exec_part in exec_parts]
        message = os.linesep.join(fails)
        if message.strip() != "":
            raise ValueError(os.linesep + message)


F = TypeVar("F", bound=Callable[..., Any])


def ffc_samples(tests: tuple[tuple[str, str, Any], ...]) -> Callable[[F], F]:
    def decorator(_: F) -> F:
        def wrapper(*args: OUTPUT) -> None:
            _self = args[0]
            for test in tests:
                func, _, expected = test
                input_data = tuple(_ for _ in test[1].splitlines())
                actual = getattr(_self, func)(input_data)
                message = (
                    f"FAILED '{func}'. Expected: '{expected}', was: '{actual}'"
                )
                assert actual == expected, message

        return cast("F", wrapper)

    return decorator
