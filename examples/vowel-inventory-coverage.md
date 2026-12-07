# Check which French vowel contrasts a teaching CSV covers

When you build a lesson from a vowel chart, record the variety of French you intend to model. A chart may use one teaching row where another source distinguishes two sounds. A missing row should leave a gap in the exercise, not turn into an error for the learner.

Consider a Québec-focused exercise with *patte/pâte* or *brin/brun*. Before adding either pair, check which labels the selected dataset actually contains. The [Office québécois de la langue française (OQLF) discussion of A](https://vitrinelinguistique.oqlf.gouv.qc.ca/24523/la-prononciation/prononciation-de-certaines-lettres/prononciation-de-la-lettre-a) gives [a] for *patte* and [ɑ] for *pâte*. Its [vowel reference](https://vitrinelinguistique.oqlf.gouv.qc.ca/22133/la-prononciation/notions-de-base-en-phonetique/les-traits-articulatoires-des-voyelles) gives [ẽ] for *brin* and [œ̃] for *brun* in its comparison of French varieties. Brackets below refer to the OQLF's phonetic transcriptions. Slash-delimited keys are the teaching labels used by this CSV.

## Run the coverage check

From the repository root, copy this into a Python session. It reads only the local CSV and uses no installed packages or audio. The keys passed to `coverage` must come from the chart under audit. For the nasal example, we inspect the chart's `/ɛ̃/` key alongside the potential `/œ̃/` key. This is not a transcription mapping from [ẽ] to /ɛ̃/.

```python
import csv
from pathlib import Path
import unicodedata

def nfc(value):
    return unicodedata.normalize("NFC", value)

with Path("french-sound-chart.csv").open(encoding="utf-8", newline="") as stream:
    vowels = {
        nfc(row["ipa"]): row["example_words"]
        for row in csv.DictReader(stream)
        if row["category"] == "vowels"
    }

def coverage(left, right):
    for key in (left, right):
        examples = vowels.get(nfc(key))
        print(f"{key}: {examples if examples is not None else 'no separate row'}")

coverage("/a/", "/ɑ/")
coverage("/ɛ̃/", "/œ̃/")
coverage("/e/", "/ɛ/")
```

The bundled CSV returns:

```text
/a/: chat | là | pâte
/ɑ/: no separate row
/ɛ̃/: vin | simple | pain
/œ̃/: no separate row
/e/: été | parler | chez
/ɛ/: mère | être | lait
```

## Turn the result into a lesson decision

- For *patte/pâte* with a model that distinguishes the vowels, get two suitable word recordings from a source with that contrast. The CSV groups *pâte* under `/a/` and cannot supply the second row.
- For *brin/brun*, use the reference's own labels and recordings. If you combine datasets, store the original source label and the variety together. Leave the second slot empty until you have a matching source. An automatic replacement with the nearest chart key would lose the distinction.
- For final `/e/` versus `/ɛ/`, both rows exist, but their examples do not establish a contrast for every word or variety. If you plan to teach *ferai/ferais*, check the two complete forms in the chosen model. If they sound alike there, practise the contrast in meaning from a full sentence.

A check like this measures **coverage of reference labels**. It does not diagnose an individual pronunciation or determine whether two words contrast for a speaker. For classroom use, the [Parle chart's comparison notes](https://getparle.app/french-sound-chart/#vowel-inventory-comparison) explain why the boundaries differ and link to the source references. [Les mêmes repères en français](https://getparle.app/resources/tableau-35-sons-francais/#vowel-inventory-comparison).

Data: `french-sound-chart.csv`, Parle / Tingnova Inc., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This example reads the CSV as published and does not copy recordings. Use the original [search example](french-sound-search.md) for accent-preserving text or IPA lookup.
