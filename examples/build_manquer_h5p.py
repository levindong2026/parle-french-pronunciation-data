"""Build the original A2 railway-station activity using a pinned H5P export."""

import argparse
import hashlib
import json
import uuid
from pathlib import Path
from zipfile import ZipFile

from build_market_price_h5p import REFERENCE_SHA256, write_entry

TITLE = "À la gare : trois sens de manquer (FLE A2)"
SOURCE = "https://getparle.app/french-speaking-course/travel-disruptions/#mission_a2_travel_disruptions_1-roleplay"
ROUNDS = (
    (
        "<p><strong>1. Le train est parti.</strong> Vous arrivez sur le quai après le départ du train pour Lille. Vous avez déjà votre billet. Que dites-vous à un ami ?</p>",
        "J’ai manqué le train pour Lille.",
        "Il manque un billet pour Lille.",
        "Le train pour Lille est annulé.",
    ),
    (
        "<p><strong>2. Regardez le panneau.</strong> Le panneau indique la destination et l’heure. Le numéro de voie n’est pas affiché. Que dites-vous ?</p>",
        "Il manque le numéro de voie.",
        "Il manque l’heure du départ.",
        "Le train a changé de voie.",
    ),
    (
        "<p><strong>3. Au guichet.</strong> Votre billet coûte dix euros. Vous avez huit euros. Comment expliquez-vous la situation ?</p>",
        "Il me manque deux euros.",
        "Il me reste deux euros.",
        "J’ai deux euros de trop.",
    ),
)


def build(reference, output):
    if hashlib.sha256(reference.read_bytes()).hexdigest() != REFERENCE_SHA256:
        raise ValueError("H5P framework export does not match the pinned source")

    with ZipFile(reference) as original, ZipFile(output, "x") as activity:
        definition = json.loads(original.read("h5p.json"))
        if definition["mainLibrary"] != "H5P.SingleChoiceSet":
            raise ValueError("Unexpected H5P content type")
        definition.update({
            "title": TITLE,
            "language": "fr",
            "defaultLanguage": "fr",
            "license": "CC BY",
            "licenseVersion": "4.0",
            "authors": [{"name": "Tingnova Inc.", "role": "Author"}],
            "source": SOURCE,
            "licenseExtras": "Situations et texte originaux de Parle / Tingnova Inc., avec assistance IA. Texte CC BY 4.0. Les bibliothèques H5P conservent leurs licences.",
        })

        content = {
            "choices": [
                {
                    "question": question,
                    "answers": [correct, *distractors],
                    "subContentId": str(uuid.uuid5(uuid.NAMESPACE_URL, f"{SOURCE}/manquer-h5p/{number}")),
                }
                for number, (question, correct, *distractors) in enumerate(ROUNDS, 1)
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
                    "Manquer le train : vous êtes arrivé après son départ. "
                    "Il manque le numéro de voie : cette information n’est pas affichée. "
                    "Il me manque deux euros : il vous faut encore deux euros. "
                    "À deux : vous arrivez après le dernier bus. Expliquez la situation et demandez s’il y a un autre bus. "
                    "Le résultat porte sur les trois réponses écrites."
                ),
            }],
            "l10n": {
                "showSolutionButtonLabel": "Voir les réponses",
                "nextButtonLabel": "Question suivante",
                "retryButtonLabel": "Recommencer",
                "solutionViewTitle": "Réponses",
                "scoreBarLabel": ":num bonnes réponses sur :total",
            },
        }

        for name in sorted(original.namelist()):
            if name != "h5p.json" and not name.startswith("content/") and not name.endswith("/"):
                write_entry(activity, name, original.read(name))
        for name, payload in (("h5p.json", definition), ("content/content.json", content)):
            write_entry(activity, name, json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.reference, args.output)
