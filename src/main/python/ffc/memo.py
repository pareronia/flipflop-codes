import json
import os
import re
import sys
from pathlib import Path

import requests

from . import FLIPFLOP_CODES_DIR
from . import FLIPFLOP_CODES_TOKEN


def get_everybody_codes_dir() -> Path:
    if FLIPFLOP_CODES_DIR in os.environ:
        return Path(os.environ[FLIPFLOP_CODES_DIR])
    if sys.platform.startswith("win"):
        return Path(os.environ["APPDATA"]) / "flipflop-codes"
    if sys.platform.startswith("linux"):
        return Path(os.environ["HOME"]) / ".config" / "flipflop-codes"
    msg = "OS not supported"
    raise RuntimeError(msg)


def get_token() -> str:
    if FLIPFLOP_CODES_TOKEN in os.environ:
        return os.environ[FLIPFLOP_CODES_TOKEN]
    file = get_everybody_codes_dir() / "token"
    return read_lines_from_file(file)[0]


def get_user_id(token: str) -> str:
    file = get_everybody_codes_dir() / "token2id.json"
    with file.open("r", encoding="utf-8") as f:
        ids = json.load(f)
    return str(ids[token])


def get_part_string(part: int) -> str:
    if part not in {1, 2, 3}:
        msg = "part should be 1, 2 or 3"
        raise ValueError(msg)
    return "a" if part == 1 else "b" if part == 2 else "c"


def get_memo_dir() -> Path:
    return get_everybody_codes_dir() / get_user_id(get_token())


def get_input_file(year: int, day: int) -> Path:
    return get_memo_dir() / f"{year}_{day:02}_input.txt"


def download_input(year: int, day: int) -> str | None:
    if day == 0:
        return None
    token = get_token()
    response = requests.get(
        url=f"https://flipflop.slome.org/{year}/{day}/input",
        headers={"Cookie": f"PHPSESSID={token}"},
        timeout=10,
    )
    return response.text


def get_input(year: int, day: int) -> tuple[str, ...] | None:
    file = get_input_file(year, day)
    if not file.exists():
        input_data = download_input(year, day)
        if input_data is None:
            return None
        write_text_to_file(file, input_data)
    return tuple(_ for _ in read_lines_from_file(file))


def get_prose_file(year: int, day: int) -> Path:
    return get_memo_dir() / f"{year}_{day:02}_prose.md"


def download_prose(year: int, day: int) -> str | None:
    if day == 0:
        return None
    token = get_token()
    response = requests.get(
        url=f"https://flipflop.slome.org/{year}/{day}",
        headers={"Cookie": f"PHPSESSID={token}"},
        timeout=10,
    )
    return response.text


def get_prose(year: int, day: int) -> str | None:
    file = get_prose_file(year, day)
    if not file.exists():
        prose = download_prose(year, day)
        if prose is None:
            return None
        write_text_to_file(file, prose)
    with file.open("r", encoding="utf-8") as f:
        return f.read()


def get_answer(year: int, day: int, part: int) -> str | None:
    prose = get_prose(year, day)
    if prose is None:
        return None
    answers = re.findall(r"Your answer was: <code>(.*)</code>", prose)
    if part <= len(answers):
        return answers[part - 1]  # type:ignore[no-any-return]
    return None


def get_title(year: int, day: int) -> str | None:
    prose = get_prose(year, day)
    if prose is None:
        return None
    m = re.search(r"h3.*-=.*uzzle.*:(.*)=-", prose)
    if m is not None:
        return m.group(1).strip()
    return None


def read_lines_from_file(file: Path) -> list[str]:
    with file.open("r", encoding="utf-8") as f:
        data = f.read()
    return data.rstrip("\r\n").splitlines()


def write_text_to_file(file: Path, text: str) -> None:
    file.parent.mkdir(exist_ok=True)
    with file.open("w", encoding="utf-8") as f:
        f.write(text)
