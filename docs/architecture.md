# Architecture

Revision 8, proposed 2026-12-16 (r7 proposed 2026-10-20). Written from the
entity pass and behavior walk of 2026-09-01/02. The principles
(docs/principles.md) are the companion: every rule traces to a principle,
every principle to one of the three charter meta-rules: is it a
well-formed Anki deck / does it implement re-derived Fluent Forever / does
it teach Thai to this learner. The specs (docs/specs/1..5) give each part
below its exact shape; where a spec and this document differ, one of them
is due a revision. Revision process: docs/principles.md.

Revision log:
- r1 2026-09-04: draft of 09-02 approved unchanged.
- r2 2026-09-04: compile moved from the aggregate's operations (§3) to
  the application services (§7); the aggregate keeps no storage
  dependency.
- r3 2026-09-11: the domain model brought level with the specs it had
  drifted from: a Sentence is clauses of Words and its identity is its
  text (spec 1 r8, spec 4 r5); fills() reads clauses, not tokens, and a
  productive Target is filled only from the sentence clozed on its word
  (spec 1 r8, r10); productive Targets derive from the profile (spec 1
  r9); a Word may mark its speaker's sex and a recording's voice follows
  the marking (spec 1 r10); every verdict key names its subject (spec 3
  r12, r21). §8 "what this architecture deletes from the current code"
  retired (that code is gone) and §9 "open at time of writing" moved to
  TODO.md. No other statement changed.
- r4 2026-10-01: the fill rule and the sentence cards restated after spec 1 r25/r26 and spec 4 r9, and the recording's voice constraint after principles r7; a sentence's cards as siblings of one note and its guid after spec 4 r11. No new decision.
- r5 2026-10-04: a sentence's cards gain an AudioCloze card per filled productive Target (spec 4 r13); order() puts the pairs first and compile stages the rest, so dues come from order() and the staging, which reads the study record (spec 1 r32, spec 4 r13); a reorder reaches Anki only through a cutover (principles r8 F8). No new decision.
- r6 2026-10-07: the deck holds its own Anki collection, synced with AnkiWeb by the deck's own process; the Mac and the phone are study clients (§5, §6, §7; spec 4 r16). User ruling 2026-10-07. Evidence: KB thai-language-anki/revision-evidence (architecture r6).
- r7 2026-10-20: a Word's pronunciation is derived and never stored, the settlement of every oracle's reading of its form on the record (spec 3 r68), not a curated fact; pronunciation adjudication is removed from the word-fact roles. User ruling 2026-10-20. Evidence: KB thai-language-anki/revision-evidence (architecture r7).
- r8 2026-12-16: the domain model and the aggregate (§2, §3) move to DESIGN.md, the one place every project keeps its model; the other sections keep their numbers. §4 brought level with spec 3 r70: the learner's ruling on a disputed reading is decisive. User decision 2026-12-16.

## 1. Shape of the system

One aggregate (the Syllabus), two ports (Provide, Assess), an adopted
external domain (Anki), and a small set of durable stores. Everything else
is derived on demand and never persisted. The learner is a backend of both
ports — the most expensive one — not a special case in the model.

Interruption is the normal case: every durable write is an append and
every append is a checkpoint. Regeneration is the normal case: anything
not in §5's durable set is recomputed without loss.

## 2. Domain model

In [DESIGN.md](../DESIGN.md), Model; spec 1 §1 and §2 give the exact shapes.

## 3. The aggregate: Syllabus

In [DESIGN.md](../DESIGN.md), Model; spec 1 §3 gives its operations.

## 4. Ports and backends

Backends are distinguished by cost, cache key, and authority — authority
is per (backend, role).

**Provide** (media and content): image corpora (Openverse, Wikimedia,
Pexels), Forvo, TTS, commission, the LLM (sentence drafting, parsing of
existing texts, word-fact drafting, query phrasing, keyword proposals),
the pair search (dictionary + G2P over Thai at large; curated seeds; LLM
proposal mechanically verified), the pronunciation oracles (local G2P
and tone engines, Wiktionary, thai-language.com: one recorded reading
per form and source), and the learner (supply — costliest).
There is no producer/filler split: all of them answer "provide X for Y"
under a query. A recording's voice constraint follows the subject's
speaker marking; an unmarked word recording is a male voice where the
word has a productive Target, an unmarked sentence recording any voice.

**Assess** (fitness of an artifact-in-role, a word fact, a finding, or a
card): the judge (LLM; keyed on rubric + subject + artifact + role — the
rubric is a parameter, so nothing invalidates, a changed rubric misses
naturally), mechanical checks (keyed on parameters + subject + artifact),
and the learner (keyed on artifact + role only; never evicted;
authoritative where qualified). Every verdict key names its subject: an
artifact shared by two subjects is two verdicts. Roles include: (picture,
word) fit; (scene picture, sentence); (sentence, target)
naturalness/register; (recording, word) QA — mechanical checks now, a
listener backend only at the rank calibration earns it; word facts
(classifier, gloss, a form's pronunciation under the spelling rules —
one oracle's reading among the others); findings (waiver); cards (flags). The learner is final
authority on picture fit, and their ruling on a disputed reading is
decisive over every oracle (spec 3 r70); a flag on a recording's tone
queues machine re-verification, and on recording roles the learner
vetoes and never ranks.

**Caching is backend policy, invisible to consumers.** Provider caches
are never evicted and double as the attempt record (entry = source,
query, result including empty, timestamp, subject): they answer
exhausted-for-now, F11 forensics, untried-lever queries, and cross-run
budget accounting. Learner-cache re-asking has exactly three channels:
role change (mechanical miss — the role is in the key; presentation at
card size is part of the question), StudyRecord contradiction (evidence
shown; may reopen "good"), learner re-rating (newest wins). Rubric-only
changes queue a challenger comparison; nothing overrides a learner
answer.

**Budget**: per-backend spend caps per run (requests, dollars, learner
attention). The sourcing loop escalates backends in cost order, learner
last; exhausted-for-now = only the learner remains; any learner input
reopens.

## 5. Durable state

1. **Curated data** — Targets; Word facts (to closure); Graphemes;
   SoundConfusion inventory and profile seed; the rulebook; learner
   profile; the frequency corpus. Human-owned, machine-drafted.
2. **Artifacts** — picture/recording/sentence content, content-addressed,
   with provenance.
3. **Port caches** — never evicted; the learner's answers and the attempt
   record live here by policy, not by kind.
4. **StudyRecords** — imported Anki reviews: (card content identity,
   compile id, timestamp, grade, time). Kept across regenerations;
   card-level evidence expires with its card, confusion/word-level
   aggregates are about the learner and survive.
5. **The deck's Anki collection** — Anki's own store of the compiled
   cards, their scheduling and the revlog, synced with AnkiWeb. Anki
   owns it; the deck imports into it and reads it, and the learner's
   clients reach it only through AnkiWeb.

Derived, never stored: order, met-at, current-best artifact, exhausted,
the sourcing queue, confusion weights (seed × StudyRecords), reports,
fills edges, the pronunciation settlement (each form's reading, fitted
from the readings on record).

## 6. Boundaries

**Anki** — adopted wholesale (note, card, template, guid, due, tags,
scheduling); zero re-litigation. The deck's own process holds the deck's
collection and syncs it with AnkiWeb; the Mac and the phone are study
clients that sync with AnkiWeb, and nothing of the deck runs on them. `compile()` translates: stable model
ids; guid from durable identity (the text for a sentence's note, whose
Cloze cards keep their words' slots; the Word for word cards); due from
order() and the staging (spec 1 §3); sibling separation for renditions;
tags carrying what StudyRecords need to map back (target, confusion,
card kind, compile id); styled cards (A8); refuses on gate failure. Anki
adapts scheduling only; content adaptation is regeneration here — the
reason StudyRecords flow back.

**Feedback screen** — an application surface over both learner backends.
Modes: proof gallery (every card rendered front/back in introduction
order, sequential, no scheduling — the primary review instrument) and
per-subject screens (gloss, current artifact + judge verdict, rejected
candidates at judgeable size, query read-only; ratings
unacceptable-none/unacceptable-use-this/acceptable/good + optional note;
supply). Presents pictures at card size — the presentation is part of the
question.

**Anki imports** — revlog → StudyRecords; flags → learner assessments.

## 7. Application services (thin by design)

- **Batch run**: derive the queue (expected gain per unit of budget),
  iterate: escalate Provide backends, assess results, append. Reports
  attempted / improved / exhausted against available. Any thickness here
  is misplaced domain logic.
- **Feedback session**: serve the screen, append learner answers.
- **Import**: revlog and flags, from the deck's collection after a sync.
- **Compile**: gate on report(), translate order(), the staging and the
  current-best artifacts into Anki's domain, label.
  The package is imported into the deck's collection, which then syncs.
