# Verify and cite the French Sound Chart teaching pack

Both editions below download as `parle-french-sound-chart-open-teaching-pack.zip`. If you are attaching audio to an LMS, checking someone else’s handout, or preparing a redistribution, check which ZIP you actually have before reusing the recordings.

| Edition | Download and credits | Audio reuse |
| --- | --- | --- |
| GitHub archive `v2026.08.27` | [Fixed release with published checksums](https://github.com/levindong2026/parle-french-pronunciation-data/releases/tag/v2026.08.27) | The original pack carries a CC BY 4.0 notice. |
| Website edition dated 23 November 2026 | [Official PDF and ZIP citation](https://getparle.app/french-sound-chart/#cite-classroom-files) and [recording credits](https://getparle.app/french-sound-chart/#audio-sources) | The Parle-authored material and 29 synthesized clips carry CC BY 4.0. Six recorded IPA examples retain their individual CC BY-SA 3.0 or 4.0 notices. |

The edition affects the sound references. The printed example words are for spelling practice. A reference clip illustrates an IPA sound and may include surrounding syllables. It does not necessarily read the printed word aloud.

## Check a downloaded ZIP

Run the [small verification script](check_teaching_pack.py) with Python 3.9 or later. It needs no packages, network access, or extraction.

```sh
python3 examples/check_teaching_pack.py /path/to/parle-french-sound-chart-open-teaching-pack.zip
```

It checks that every file other than the manifest is listed exactly once, checks each listed byte count, hashes the contents, and prints the ZIP’s own SHA-256. Compare that first line with the relevant known hash:

| Copy checked | Archive SHA-256 |
| --- | --- |
| `v2026.08.27` | `1d9f22ed19ef84d2dfa2c00414846d07fab401e66221464b13e36ba9cbba2e7b` |
| Website edition checked on 8 December 2026 | `511f680f8a06004af6f33939999c007a863a79d0883c39236b2b3f20b756f718` |

The website link may serve a later edition in future. A valid internal manifest checks consistency only. To confirm that a ZIP matches a specific release, obtain the reference digest separately from the publisher.

## Reuse one example in class

Suppose you pair the website ZIP’s `audio/phonemes/phoneme_eu_ouvert.m4a` with a worksheet. Open that ZIP’s `LICENSE.txt` and find the exact path. It credits [JøMa’s original /œ/ recording](https://commons.wikimedia.org/wiki/File:Open-mid_front_rounded_vowel.ogg) under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Retain the credit, source and licence link. The pack also records the AAC conversion and gain change. If you make a further adaptation, indicate your changes and follow the recording’s ShareAlike terms.

For a reference lesson in French, use the [French-language 35-sound chart](https://getparle.app/resources/tableau-35-sons-francais/). For printable lesson ideas, see the [open classroom resources](https://getparle.app/french-pronunciation-teaching-resources/).
