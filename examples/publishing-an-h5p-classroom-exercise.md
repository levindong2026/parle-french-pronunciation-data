# Publish an H5P classroom exercise with a verifiable download

A catalogue can ingest a valid download URL and still leave it out of the reader interface. An H5P file can also pass an integrity check and fail to import in a particular learning platform. This case study shows how to check the catalogue, reader journey and classroom file independently.

The example is a six-question French spelling-to-sound exercise. Learners say each word and choose the sound represented by the highlighted letter or letters. For example, the highlighted **ll** in *fille* represents /j/, while **ll** in *ville* represents /l/. The exercise scores the selected answers only.

## 1. Keep the landing page and the package separate

Use one stable URL for the [browser exercise and answer key](https://getparle.app/blog/french-ill-y-sound-pronunciation/#a-six-word-y-and-ill-self-test). Publish each version of the importable file at its own stable download URL. A learner can use the web exercise without H5P. An instructor can download the package and import it into a compatible H5P environment.

This example uses the Single Choice Set content type. Consult [H5P’s reuse instructions](https://h5p.org/reuse-h5p-content) when the receiving system’s editor is unfamiliar. The local preview used h5p-standalone 3.8.2 with Single Choice Set 1.11.44. Test a fresh import in your receiving system, which may use different libraries or restrict imports. The example was played in a local preview; it has no verified import result for a particular hosted LMS.

## 2. Pin the bytes that teachers receive

Download the activity and the SHA-256 manifest from the [versioned release](https://github.com/levindong2026/parle-french-pronunciation-data/releases/tag/y-ill-h5p-v1.0.0). Put them in the same directory and run this read-only check.

```sh
shasum -a 256 -c SHA256SUMS.txt
```

This release contains an 833,968-byte package. A matching checksum establishes file identity. It leaves compatibility, accessibility and lesson quality for separate checks.

In the receiving player, use the keyboard to move through all six questions. Try one wrong answer to make sure the feedback explains the distinction. In the local test, choosing /l/ in *stylo* and the correct choice for the other five words gave 5/6 and exposed the worked feedback. Retry returned to the first unanswered question.

## 3. Give the catalogue structured metadata, then check the reader page

The [General Metadata Profile for Educational Resources (AMB)](https://dini-ag-kim.github.io/amb/latest/#encoding) uses an `encoding` array for a downloadable representation of a resource. The [published metadata record](../metadata.yml) keeps the existing learning-resource ID and adds the H5P package like this.

```yaml
encoding:
  - type: MediaObject
    contentUrl: https://github.com/levindong2026/parle-french-pronunciation-data/releases/download/y-ill-h5p-v1.0.0/French-Y-and-ILL-Self-Test.h5p
    encodingFormat: application/zip
    contentSize: "833968"
    sha256: "53f456afec1ab53ce6b184f06195f920c7a8a4ed8c1675975db683f6396a8f54"
```

An exact-ID lookup in the [OERSI search API](https://oersi.gitlab.io/oersi-pages/en/docs/integrate/metadata-search/) confirmed one record with the expected package URL, size and hash. The [public catalogue detail](https://oersi.org/resources/aHR0cHM6Ly9nZXRwYXJsZS5hcHAvYmxvZy9mcmVuY2gtaWxsLXktc291bmQtcHJvbnVuY2lhdGlvbi8jYS1zaXgtd29yZC15LWFuZC1pbGwtc2VsZi10ZXN0) showed the exercise description and a **to material** button. In the observed detail interface, that button opened the web lesson and there was no separate H5P download anchor. The web lesson offers the file beside the exercise. One download from the public website matched the pinned release bytes.

When publishing your next exercise, check the record, the visitor’s click path and the downloaded file. This catches a missing download button even when the importer accepts the metadata.

The exercise and answer notes are adapted from Lexique 3.83, with credit to Boris New, Christophe Pallier and colleagues, and to Tingnova Inc. Those materials use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The bundled H5P libraries retain their own licences. This first-party case study was drafted with AI assistance and checked against the released file and observed interfaces.
