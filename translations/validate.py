from __future__ import annotations

import json
import re
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
LOCALES = FOLDER / "locales"
CODES = "en pl ar br cn cz de es esmx fr hu it jp kr ru tr ua zh".split()
OWN = {"en", "pl"}  # written from the code, always complete
NO_SPACES = {"cn", "jp", "zh"}  # scripts that do not put spaces between words
STATUSES = {"needs review", "reviewed"}
KEY = re.compile(r"[A-Z0-9]+(_[A-Z0-9]+)+")
FIELD = re.compile(r"\{[^{}]*\}")
LITERALS = re.compile(r"W3MP|Steam|Discord|UPnP|CGNAT|\.dll|\.log|\.exe|\.cmd|--[a-z-]+|(?<![A-Z])(?:UDP|LAN|VPN|IP|DLSS|FSR|XeSS)(?![A-Z])")


def unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}

    for key, value in pairs:
        if key in result:
            raise ValueError(f"{key!r} is there twice")

        result[key] = value

    return result


def read_catalog(path: Path) -> tuple[str, dict[str, object]]:
    """The status and the texts of a language file. Anyone may edit it, so its shape is checked here."""
    catalog: object = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)

    if not isinstance(catalog, dict):
        raise ValueError("is not a JSON object")

    for name in ("status", "texts"):
        if name not in catalog:
            raise ValueError(f"has no {name!r}")

    status, texts = catalog["status"], catalog["texts"]

    if not isinstance(status, str) or status not in STATUSES:
        raise ValueError(f"status is one of {sorted(STATUSES)}")

    if not isinstance(texts, dict):
        raise ValueError("'texts' is not a JSON object")

    return status, texts


def fields(text: str) -> list[tuple[str, str]]:
    """What std::vformat puts into the text: {} counts up, {1} names its place."""
    found: set[tuple[str, str]] = set()
    following = 0

    for field in FIELD.findall(text):
        number, _, spec = field[1:-1].partition(":")

        if not number:
            number = str(following)
            following += 1

        found.add((number, spec))

    return sorted(found)


def broken(english: str, text: object, code: str, signs: dict[str, str]) -> str:
    """Why this translation cannot be used, or nothing."""
    if not isinstance(text, str):
        return "needs one text"

    if not text.strip():
        return "is empty"

    if re.search(r"[\x00-\x09\x0b-\x1f\ud800-\udfff\ufffd]", text):
        return "has a control sign or a broken letter"

    if fields(english) != fields(text) or re.search(r"[{}]", FIELD.sub("", text)):
        return f"needs the same fields {FIELD.findall(english)}"

    if re.findall(r"\n+", english) != re.findall(r"\n+", text):
        return "needs the same line breaks"

    if re.search(r"[\u2013\u2014]", text):
        return "has a dash, write two sentences or a comma"

    if code in signs:
        missing = sorted(set(text) - set(signs[code]) - {"\n"})

        if missing:
            return f"has signs the game's font does not have: {''.join(missing)}"

    return ""


def doubtful(english: str, text: str, code: str) -> str:
    """What is probably wrong, but can be used."""
    names = LITERALS.findall(english)

    if names and sorted(names) != sorted(LITERALS.findall(text)):
        return f"should keep {', '.join(names)}"

    if code in NO_SPACES:
        return ""

    if english.startswith(" ") != text.startswith(" "):
        return "should have the space at its beginning, a name or a number stands there"

    if english.endswith(" ") != text.endswith(" "):
        return "should have the space at its end, a name or a number stands there"

    return ""


def check_texts(
    texts: dict[str, object], code: str, source: dict[str, str], signs: dict[str, str]
) -> tuple[list[str], list[str]]:
    """The errors and the notes about the texts of one language."""
    errors: list[str] = []
    notes: list[str] = []

    for key, text in texts.items():
        if key not in source:
            errors.append(f"{key} is not a key of en.json")
            continue

        error = broken(source[key], text, code, signs)

        if error:
            errors.append(f"{key} {error}")
        elif isinstance(text, str):
            note = doubtful(source[key], text, code)

            if note:
                notes.append(f"{key} {note}")

    return errors, notes


def print_notes(notes: dict[str, list[str]]) -> None:
    """The same new text is missing in every language: say it once."""
    for note, codes in notes.items():
        everywhere = set(codes) >= set(CODES) - OWN
        languages = "all" if everywhere else " ".join(codes)
        print(f"note: {note} ({languages})")


def all_texts() -> dict[str, str]:
    """The English text of every key. pl.json has the same keys."""
    english, polish = (read_catalog(LOCALES / f"{code}.json")[1] for code in ("en", "pl"))
    different = sorted(set(english) ^ set(polish))

    if different:
        raise ValueError(f"en.json and pl.json need the same keys: {', '.join(different[:5])}")

    wrong = [key for key, text in english.items() if not KEY.fullmatch(key) or not isinstance(text, str)]

    if wrong:
        raise ValueError(f"en.json needs keys like SEARCH_CLEAR, each with one text: {', '.join(wrong[:5])}")

    return {key: str(text) for key, text in english.items()}


def report() -> int:
    """Print what is wrong with the translations. The result is the exit code."""
    signs: dict[str, str] = json.loads((FOLDER / "characters.json").read_text(encoding="utf-8"))

    try:
        source = all_texts()
    except (ValueError, OSError) as problem:
        print(f"ERROR {problem}")
        return 1

    errors: list[str] = []
    notes: dict[str, list[str]] = {}
    lines: list[str] = []

    for code in CODES:
        name = f"{code}.json"

        try:
            status, texts = read_catalog(LOCALES / name)
        except (ValueError, OSError) as problem:
            errors.append(f"{name}: {problem}")
            continue

        text_errors, text_notes = check_texts(texts, code, source, signs)
        missing = [key for key in source if key not in texts]
        unused = [key for key in texts if key not in source]

        errors += [f"{name}: {error}" for error in text_errors]

        for note in text_notes + [f"missing {key}: {source[key]!r}" for key in missing]:
            notes.setdefault(note, []).append(code)

        lines.append(
            f"{code:5}{len(source) - len(missing):5} of {len(source)}, {len(missing)} in English, "
            f"{len(unused)} unused, {status}"
        )

    for path in sorted(LOCALES.glob("*")):
        if path.stem not in CODES or path.suffix != ".json":
            errors.append(f"{path.name} is not a language of the game")

    print_notes(notes)
    print("\n".join(lines))

    if errors:
        print("\n".join(f"ERROR {error}" for error in errors))
        return 1

    print("OK: no broken translations")

    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(report())
