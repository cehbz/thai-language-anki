# thai-language-anki

A Fluent Forever-style Anki deck for colloquial spoken Thai, sourced, checked and kept current by machine.

## What
`thai-syllabus` builds and maintains one learner's Thai deck. It decides what to learn and in what order, finds pictures, recordings and example sentences for it, has every candidate checked before it reaches a card, and compiles the result into Anki. What the learner does in Anki, and says about the cards on a review site, decides what it does next. The deck trains the ear first: the contrasts of the Thai sound system come before vocabulary, and a word is heard before its written form is shown.

## Why
To learn conversational Thai: understanding and speaking it are the goal, and reading is a bonus. I like Fluent Forever's method but not everything about the commercial version, and I wanted to see if I could build a useful deck myself.

## How
The domain model is in [DESIGN.md](DESIGN.md). Every rule the deck is held to comes from a written principle ([docs/principles.md](docs/principles.md)). The curated facts are YAML files under their own git history; every answer from a source, the judge or the learner is appended to a SQLite record, beside the media, the adopted sentences and the imported reviews; what to study and what to source next are derived from them. Pictures come from image libraries and, failing those, an image generator, recordings from Forvo and text-to-speech, and sentences from Claude, which also judges candidates, by default through Claude Code on a subscription. A word's pronunciation is settled from several independent sources rather than trusted to one. An hourly job spends the subscription's spare allowance on sourcing, then updates the deck through Anki's own library and AnkiWeb. It is Python, with a small Go tool that fetches media.

## How it differs
The other Thai decks I found online don't follow Fluent Forever's method. Fluent Forever's own app does, but it's too expensive and I don't like how it does pictures. Here the program finds and checks each picture, and I can reject it, replace it or say what to look for.

## What it doesn't do
It isn't a ready-made deck: the repo holds the program and word data, not cards to download. It teaches one register, male colloquial Central Thai, and no regional speech; Northern Thai is wanted but parked. Nothing listens to the learner: they grade their own speaking against the recording. There is no app to study in, since that is Anki's job.

## More
- Design documents: [architecture](docs/architecture.md), [principles](docs/principles.md) and the [specs](docs/specs/), which give each part's exact shape.
- Install: `uv sync`, with `--extra nlp` for the local pronunciation engines and `--extra llm` for the Anthropic API; `go build -o DIR ./cmd/...` in `tools/mediafetch`, whose two programs the deck's configuration names; and `ffmpeg`.
- Use: `uv run thai-syllabus --help`. A deck's files are in [spec 2](docs/specs/2-durable-state.md) and its configuration in [spec 3, section 8](docs/specs/3-ports-and-run.md).
- Unattended operation: [tools/systemd/README.md](tools/systemd/README.md).
- The word frequency list and its sources: [docs/data.md](docs/data.md).
- Tests: `uv run pytest`, and `go test ./...` in `tools/mediafetch`.
