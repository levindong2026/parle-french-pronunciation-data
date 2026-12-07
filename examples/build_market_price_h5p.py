"""Build Parle’s A1 French market-price H5P from the pinned framework export."""

import argparse
import hashlib
import json
import uuid
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

REFERENCE_SHA256 = "db11ba42647411182bed2880c95199a98db6dba5134bb038fd416d8e23b96cd8"
TITLE = "At the Market: Confirm a Price in French (A1)"
SOURCE = "https://getparle.app/blog/french-shopping-phrases-pronunciation/#prepare-for-a-price-and-a-quantity"
ROUNDS = (
    (
        '<p><strong>1. Confirm the price.</strong> The label reads <span lang="fr">2,50 €</span>. The seller says <span lang="fr">« Ça fait deux euros cinquante. »</span> Which reply confirms that amount?</p>',
        "Deux euros cinquante, c’est bien ça ?",
        "Deux euros cinq, c’est bien ça ?",
        "Cinq euros vingt, c’est bien ça ?",
    ),
    (
        '<p><strong>2. Confirm the total.</strong> The strawberries cost <span lang="fr">2,50 € chacune</span>. You buy two and the seller says <span lang="fr">« Pour les deux, ça fait cinq euros. »</span> Which reply confirms the total for both?</p>',
        "Cinq euros pour les deux, c’est bien ça ?",
        "Cinq euros chacune, c’est bien ça ?",
        "Deux euros cinquante pour les deux, c’est bien ça ?",
    ),
    (
        '<p><strong>3. Ask again.</strong> You missed the amount and cannot read the label. What do you say before you pay?</p>',
        "Pardon, vous pouvez répéter le prix ?",
        "Je peux payer par carte ?",
        "C’est bien six euros ?",
    ),
)


def content_payload():
    return {
        "choices": [
            {
                "question": question,
                "answers": [correct, *distractors],
                "subContentId": str(uuid.uuid5(uuid.NAMESPACE_URL, f"{SOURCE}/market-h5p/{number}")),
            }
            for number, (question, correct, *distractors) in enumerate(ROUNDS, start=1)
        ],
        "behaviour": {
            "autoContinue": False,
            "soundEffectsEnabled": False,
            "enableRetry": True,
            "enableSolutionsButton": True,
            "passPercentage": 100,
        },
        "overallFeedback": [{
            "from": 0,
            "to": 100,
            "feedback": (
                "Deux euros cinquante means €2.50. Pour les deux gives the price for both; chacune gives the price for one. "
                "If you miss the amount, ask the seller to repeat the price. Now say how you would confirm €3.20: "
                "Trois euros vingt, c’est bien ça ? The score covers three written choices."
            ),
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
    entry = ZipInfo(name, (2026, 12, 8, 0, 0, 0))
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
            "license": "CC BY",
            "licenseVersion": "4.0",
            "authors": [{"name": "Tingnova Inc.", "role": "Author"}],
            "source": SOURCE,
            "licenseExtras": "Original scenario and text by Parle / Tingnova Inc. with AI assistance. Text CC BY 4.0. H5P libraries retain their own licenses.",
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
    args = parser.parse_args()
    build(args.reference, args.output)
