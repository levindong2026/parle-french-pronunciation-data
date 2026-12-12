# Parle French Sound Search

Which sounds are listed for **ou**? Which for **où**? This small Python 3 command-line tool searches 35 French teaching entries. It prints a JSON array of matching IPA labels in source order. It runs offline with the standard library.

From this directory, try:

```sh
python3 examples/search_french_sounds.py french-sound-chart.csv spelling ou
python3 examples/search_french_sounds.py french-sound-chart.csv spelling où
python3 examples/search_french_sounds.py french-sound-chart.csv ipa '/ɛ̃/'
```

Expect `["/u/", "/w/"]`, `["/u/"]` and `["/ɛ̃/"]`. Compare *tout* and *oui* on the [audio chart](https://getparle.app/french-sound-chart/). Ask a learner why the first search returns two possibilities. A spelling by itself cannot identify which sound occurs in a particular word.

An empty list means no explicit match in this teaching inventory. It says nothing about whether a word exists. Use slash-delimited labels in IPA mode. See the [normalization guide](examples/french-sound-search.md) for examples and attribution.

Run `python3 -m unittest discover -s tests` to check the bundled data and lookup logic.

This standalone distribution uses the unchanged program, examples, tests, CSV and repository license from [Parle's source revision](https://github.com/levindong2026/parle-french-pronunciation-data/tree/9f5acc64521c4b29ef5ead9965fda872345f2614). Chart data by Parle, Tingnova Inc., CC BY 4.0. No audio, app assets or third-party tools are bundled.
