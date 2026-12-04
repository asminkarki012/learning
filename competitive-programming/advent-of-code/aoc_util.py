import inspect
import os
from pathlib import Path
from urllib.request import Request, urlopen


def get_input(year: int, day: int) -> str:
    caller_file = Path(inspect.stack()[1].filename).resolve()
    input_path = caller_file.parent / "input.txt"

    # Reuse locally cached input
    if input_path.exists():
        return input_path.read_text().strip()

    session = os.getenv("AOC_SESSION")

    if not session:
        raise RuntimeError("Set your AOC_SESSION environment variable.")

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    request = Request(
        url,
        headers={
            "Cookie": f"session={session}",
            "User-Agent": "Personal AoC puzzle downloader",
        },
    )

    with urlopen(request) as response:
        data = response.read().decode("utf-8")

    if "<html" in data.lower() or "please log in" in data.lower():
        raise RuntimeError("Invalid AoC session or unexpected response.")

    if not data.strip():
        raise RuntimeError("AoC returned empty input.")

    input_path.write_text(data)

    return data.strip()
