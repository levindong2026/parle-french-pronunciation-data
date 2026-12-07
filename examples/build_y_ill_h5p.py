"""Build the Parle spelling-to-sound activity from its pinned H5P framework export."""
import argparse
import hashlib
import json
import uuid
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

REFERENCE_SHA256 = "db11ba42647411182bed2880c95199a98db6dba5134bb038fd416d8e23b96cd8"
TITLE = "French Y and ILL: six-word spelling-to-sound self-test"
SOURCE = "https://getparle.app/blog/french-ill-y-sound-pronunciation/#a-six-word-y-and-ill-self-test"
WORDS = [
    ("st<strong>y</strong>lo", "/i/"),
    ("pa<strong>y</strong>s", "/i/"),
    ("<strong>y</strong>eux", "/j/"),
    ("pa<strong>y</strong>er", "/j/"),
    ("fi<strong>ll</strong>e", "/j/"),
    ("vi<strong>ll</strong>e", "/l/"),
]
SOUNDS = ("/i/", "/j/", "/l/")


def content_payload():
    choices = []
    for number, (word, correct) in enumerate(WORDS, start=1):
        choices.append({
            "question": f"<p>Which sound does the bold spelling represent in {word}?</p>",
            "answers": [correct] + [sound for sound in SOUNDS if sound != correct],
            "subContentId": str(uuid.uuid5(uuid.NAMESPACE_URL, f"{SOURCE}/{number}")),
        })
    return {
        "choices": choices,
        "behaviour": {
            "autoContinue": False,
            "soundEffectsEnabled": False,
            "enableRetry": True,
            "enableSolutionsButton": True,
            "passPercentage": 100,
        },
        "overallFeedback": [{
            "from": 0, "to": 100,
            "feedback": "Check the highlighted spelling and compare fille with ville. The result counts these six written choices only.",
        }],
        "l10n": {
            "showSolutionButtonLabel": "Show answers",
            "nextButtonLabel": "Next question",
            "retryButtonLabel": "Try again",
            "solutionViewTitle": "Answers",
            "scoreBarLabel": ":num out of :total written choices correct",
        },
    }


def write_entry(archive, name, data):
    entry = ZipInfo(name, (2026, 12, 7, 0, 0, 0))
    entry.compress_type = ZIP_DEFLATED
    archive.writestr(entry, data)


def build(reference, output):
    if hashlib.sha256(reference.read_bytes()).hexdigest() != REFERENCE_SHA256:
        raise ValueError("H5P framework export does not match the pinned source")
    with ZipFile(reference) as original, ZipFile(output, "x") as activity:
        definition = json.loads(original.read("h5p.json"))
        if definition["mainLibrary"] != "H5P.SingleChoiceSet":
            raise ValueError("Unexpected H5P content type")
        definition.update({
            "title": TITLE,
            "language": "en",
            "license": "CC BY-SA",
            "licenseVersion": "4.0",
            "authors": [{"name": "Tingnova Inc.", "role": "Author"}],
            "source": SOURCE,
            "licenseExtras": "Written content adapted from Lexique 3.83 (Boris New and Christophe Pallier et al.) and Parle. Content license is CC BY-SA 4.0. H5P libraries retain their own licenses.",
        })
        for name in sorted(original.namelist()):
            if name.endswith("/") or name.startswith("content/") or name == "h5p.json":
                continue
            write_entry(activity, name, original.read(name))
        for name, payload in (("h5p.json", definition), ("content/content.json", content_payload())):
            write_entry(activity, name, json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path)
    options = parser.parse_args()
    build(options.reference, options.output)
