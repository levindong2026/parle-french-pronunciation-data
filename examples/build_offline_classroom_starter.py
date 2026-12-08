"""Combine the classroom instructions with the published standalone lookup."""

import argparse
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLASSROOM = ROOT / "docs/sound-lookup/classroom-template"
LOOKUP_SHA256 = "908853cad5a07d45b4b1e1ad3ef518229f4d0ed5d5b1e724751cc3c0bf79055b"


def build(lookup: bytes, lesson: str) -> str:
    if hashlib.sha256(lookup).hexdigest() != LOOKUP_SHA256:
        raise ValueError("Use the published French Sound Lookup v1.0.0 HTML file.")

    html = lookup.decode("utf-8")
    predict = lesson.split('<h2 id="predict">', 1)[1].split(
        '<h2 id="lookup">', 1
    )[0].rstrip()
    speaking = lesson.split('<h2 id="use">', 1)[1].split(
        '<h2 id="reuse">', 1
    )[0].rstrip()
    before_search = f"""<div class="intro">
      <h1>Can the letter <span lang="fr">o</span> represent two sounds?</h1>
      <p>A1 French · About five minutes · Offline classroom edition</p>
    </div>
    <section class="method" aria-labelledby="predict">
      <h2 id="predict">{predict}
      <p>Say <span lang="fr">vélo</span> and <span lang="fr">porte</span> aloud, then choose <strong>o</strong> in the lookup. Find one word in each result.</p>
    </section>
    """
    after_search = f"""<section class="method" aria-labelledby="use">
      <h2 id="use">{speaking}
      <p>The activity and lookup work offline. When you have internet, compare the two vowels on the <a href="https://getparle.app/french-sound-chart/">Parle chart with reference audio</a>.</p>
    </section>
  """
    start = html.index('<div class="intro">')
    form = html.index('<div class="workbench">', start)
    after_form = html.index('<section class="method" aria-labelledby="lesson-heading">', form)
    main_end = html.index("</main>", after_form)
    html = html[:start] + before_search + html[form:after_form] + after_search + html[main_end:]
    title = "French Sound Lookup by Spelling or IPA | Parle Open Teaching Resources"
    return html.replace(title, "French Vowel Classroom Starter | Parle French Lab", 1).replace(
        'type="text" value="ou"', 'type="text" value=""', 1
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("standalone_lookup", type=Path)
    args = parser.parse_args()
    html = build(args.standalone_lookup.read_bytes(), (CLASSROOM / "index.html").read_text())
    (CLASSROOM / "french-vowel-classroom-offline.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
