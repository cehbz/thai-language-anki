# Spec 5: The feedback screen

Revision 25, proposed 2026-12-16 against principles r9 and architecture r8.
Revision process: docs/principles.md.

Revision log:
- r1 2026-09-04: promoted as written.
- r2 2026-09-04: excluded and unreachable in stats and on the subject screen.
- r3 2026-09-04: supply by kind through the ingest path; directions recorded
  as directions; two endpoints added; flags on the subject screen; the
  screen consumes the run's derivations.
- r4 2026-09-11: the header's re-check narrative and the learner key
  encoding (spec 3 §4 owns it) removed; no behavior changed.
- r5 2026-09-11: a gallery note records the card as shown and is listed
  under the card, marked stale once the card no longer shows what it
  named; a note that fails to save stays in the box and says so.
  Evidence: KB thai-language-anki/revision-evidence (spec 5 r5).
- r6 2026-09-12: a rate question shows every compiled card of its
  subject, front and back, through the model's own template and CSS,
  above the artifact block; with no current artifact it offers only
  "none of these" and "use the picked candidate" and says so. User ruling
  2026-09-12: the screen shows at least what the Anki cards show,
  formatted like them. Evidence: KB thai-language-anki/revision-evidence
  (spec 5 r6).
- r7 2026-09-12: a rate question requires a candidate (a need with none
  waits for the machine while a source is left, and arrives as a
  direction request once exhausted); a recording renders as a player; a
  rejected candidate shows its deciding verdict (mechanical on a
  recording, judge on a picture); the empty-artifact text names the
  check. User approval 2026-09-12. Evidence: KB
  thai-language-anki/revision-evidence (spec 5 r7).
- r8 2026-09-13: the deciding verdict is the highest-authority backend's
  verdict on the artifact, not the role's first backend's; a recording
  only the judge rejected showed "no verdict yet". User approval
  2026-09-13.
- r9 2026-09-13: `n` comments on any card or question (a session
  comment anchors on the subject under card kind "question", recording
  the question kind, the artifact kind, the subject kind and what was
  shown); a comment's identity is derived from its own row; every
  rendered card carries its type label with the one-line meaning of
  that card as a tooltip (the table lives with the models, spec 4 §1);
  the sentence Listening back labels its target word; a question names
  its subject in words (a word's Thai, id and meaning; a sentence's text
  and gloss), never a sha; the subject's comments are listed under a
  question, each "unread" until a run reads it (r10). User approval
  2026-09-13. Evidence: KB thai-language-anki/revision-evidence (spec 5
  r9).
- r10 2026-09-13: under each comment the screen shows its reading once
  a run has read it (spec 3 r30): the reading line, one label per
  action taken ("direction for the picture search: …", "sentence
  retired: …", "replacement drafted: …", "rating N on the …", "gloss
  on: …", "no action: …") and per request the deck could not act on
  ("no action available: …"); a strike control writes a veto row
  against that reading (spec 2 r15), after which every fold ignores the
  rows it produced and the reading shows as struck; a retirement
  stands; the stats history shows comments_read, comment_actions and
  comment_unactionable per run. User approval 2026-09-13. Evidence: KB
  thai-language-anki/revision-evidence (spec 5 r10).
- r11 2026-09-13: a generated candidate (spec 3 r34's illustrator,
  provenance `generated`) is captioned "generated" wherever the screen
  shows it, current or rejected; the learner vetoes or prefers it from
  the card like any other; the stats history shows covered_new and the
  spend per newly covered need per run. User approval 2026-09-13.
  Evidence: KB thai-language-anki/revision-evidence (spec 5 r11).
- r12 2026-09-17: a chart cell (spec 3 r41's glyph source, provenance
  `glyph`) is captioned "glyph" wherever the screen shows it, current or
  rejected, as a generated candidate is captioned "generated"; the
  grapheme card's own meaning is unchanged. User approval 2026-09-17.
  Evidence: KB thai-language-anki/revision-evidence (spec 5 r12).
- r13 2026-09-18: with no current artifact, "none of these" writes one
  veto per candidate the screen showed, and a need whose every candidate
  is vetoed is not asked as a rate question; every candidate list the
  learner looks over is judge-passed first, then newest -- a rate
  question's thumbnails in full, a direction request's best candidates
  as each source's newest, at most five.
  User approval 2026-09-18. Evidence: KB
  thai-language-anki/revision-evidence (spec 5 r13).
- r14 2026-09-19: a rendition question renders a player per member with
  the member's Thai, IPA and gloss, the confusion and the speaker; 1 is
  the veto, 3/4 a note, and no key retires a pair (a pair is exact by
  construction and the learner cannot hear the contrast it drills; the
  learner's evidence on pairs is the drill log). User approval 2026-09-19.
  Evidence: KB thai-language-anki/revision-evidence (spec 5 r14).
- r15 2026-09-25: every action post shows a working state and, on failure,
  the server's error on the item, which stays open for retry; the server
  answers every failed post with a JSON error; a supplied path expands `~`
  and accepts a `file:` URL. User ruling 2026-09-25. Evidence: KB
  thai-language-anki/revision-evidence (spec 5 r15).
- r16 2026-09-27: the supply action is offered on every question about a
  picture or recording, not only on an exhausted need: a learner-supplied
  artifact is final whatever sources remain (F9). User ruling 2026-09-27.
  Evidence: KB thai-language-anki/revision-evidence (spec 5 r16).
- r17 2026-10-01: a need with an unvetoed candidate still awaiting its verdict is not a direction request and is not counted exhausted (spec 3 r55). User ruling 2026-10-01. Evidence: KB thai-language-anki/revision-evidence (spec 5 r17).
- r18 2026-10-02: a word's sentence need is a direction request at spec 3 r60's ask cap, whatever the asks answered, once no draft of those asks awaits its verdict; what was tried is how many of those asks drafted and their no-fit reasons; a classifier's question names its nouns; a word wanting several sentences (spec 1 r30) shows how many fill it of how many it wants; the typed direction is given to the drafter on the word's prompt line. User ruling 2026-10-02.
- r19 2026-10-03: the direction question waits only on a pending sentence verdict on a text the word's asks drafted; a scene-picture question on such a text does not hold it. Defect fix. Evidence: KB thai-language-anki/revision-evidence (spec 5 r19).
- r20 2026-10-04: the gallery orders cards by their own due, not note by note; the AudioCloze card (spec 4 r13) carries its type and one-line meaning like every card type, in the gallery, on a rate question and in the comment pass. User ruling 2026-10-04. Evidence: KB thai-language-anki/revision-evidence (spec 5 r20).
- r21 2026-10-07: a supply is a file's bytes, pasted into the supply box, dropped on it or chosen with its picker (a phone's photo library or camera), posted with the answer and ingested as a URL's bytes are, its origin the file's name; or a URL; supply by path is removed. The review site binds to the address providers.yaml `review.host` names, loopback by default. User ruling 2026-10-07. Evidence: KB thai-language-anki/revision-evidence (spec 5 r21).
- r22 2026-10-07: a check request (subject, artifact, note) put by a run or a session is asked first: the artifact, the cards that use it and the note, rated unacceptable/acceptable/good with an optional note; an answer closes it, as does the artifact leaving every card. User ruling 2026-10-07. Evidence: KB thai-language-anki/revision-evidence (spec 5 r22).
- r23 2026-10-20: the stats screen lists each blocked pair (a pairs.yaml pair either pair rule blocks): its members (Thai and gloss), each blocking finding with its evidence, and its cure (replaced by a pair, awaiting evidence from named families, or needs a ruling), derived, never stored. User ruling 2026-10-20. Evidence: KB thai-language-anki/revision-evidence (spec 5 r23).
- r24 2026-10-20: a pronunciation ruling question (spec 3 r70), asked after the check requests: the form, its gloss, the pairs it blocks, each distinct reading on record with the oracles that gave it in Paiboon romanization, the word's current-best recording, an instruction to ask a Thai speaker, a choice of reading or "can't tell", and a note of who or what was consulted. User ruling 2026-10-20. Evidence: KB thai-language-anki/revision-evidence (spec 5 r24).
- r25 2026-12-16: §4 brought level with r21: the site has no login, and the address it is bound to is configured. User decision 2026-12-16.

Scope: the learner-backend transport — the local web surface where the
learner answers the system's questions and reviews the deck. Policy lives
in spec 3's derivations; this surface only presents and records.

## 1. Modes

**Proof gallery**: every card rendered front/back in introduction order,
each card at its own due (spec 4 §2; r20), sequential, no scheduling;
per-card one-line comments (`n`; r9); pair drill with per-confusion
accuracy logging; gloss overlay; stats. A note appends as a learner
assessment row via RecordWriter, recording the card as shown: the
artifact shas it displayed, the sentence text for a sentence card, and
the syllabus state id. The card lists its notes thereafter, each marked
stale once the card no longer shows what the note named (F9: an answer
is about the thing shown). Every rendered card, gallery or question,
shows its type (family and kind as `/api/cards` reports them) with the
one-line meaning of that card type as a tooltip (r9), the AudioCloze
card's included (r20). A comment is listed with its reading under it in
both modes — "unread" until a run has read it (r10). Under each comment:
`unread`, or its reading with the actions taken and the unactionable
requests, and a strike control that writes a veto row against that
reading; folds that consume a comment-derived row (directions, ratings)
ignore vetoed ones, and a replacement sentence the struck reading
drafted is no longer adoptable (it drops out of the drafts the run reads
back); a retirement inferred from a comment acts at once and striking it
re-adopts nothing (r10). A note that fails to save stays in the box with
a visible failure and retries on Enter; a strike that fails to save says
so beside the control and the reading is left as it was. Drill results
append as study-adjacent evidence rows.

**Question session**: serves the spec-3 queue, capped by the
learner-attention budget (default 20/session, configurable), open check
requests first (kind 5, r22), then pronunciation rulings (kind 6, r24),
then highest expected gain first. Pull-based: the learner answers any number and
stops; unanswered questions stay queued. Question kinds:

1. **Rate a picture** (word or scene role): shows the English gloss (and
   for scenes the sentence gloss), every compiled card of the subject
   front and back through the model's own template and CSS (what
   `/api/cards` serves the gallery; r6), the current artifact WITH the
   judge's verdict line, rejected candidates as thumbnails at judgeable
   size (click to enlarge), each captioned with its deciding verdict
   (the newest fresh verdict by the highest-authority backend that has
   one on the artifact, the same rule ranking uses; r7, r8) -- a
   generated picture (spec 3 §5's illustrator) is captioned `generated`
   as well, current or rejected (r11), and an alphabet-chart cell
   (spec 3 §3's glyph) `glyph` (r12); a recording
   renders as a player wherever a picture would be a thumbnail, the
   query read-only. A rendition question shows each member (Thai, IPA,
   gloss) with a player for that member's own recording under the
   current rendition, the confusion and the speaker (r14); on its
   veto-only role 1 is the veto (a TTS rendition then takes another
   voice, spec 3 r48), 3/4 a note; there is no learner act on the pair
   itself. Actions: 1
   unacceptable-none / 2 unacceptable-use-this (then pick a thumbnail) /
   3 acceptable / 4 good; optional one-line note (the Direction). With
   no current artifact only 1 (none of these) and 2 (use the picked
   candidate) are offered, and the block says so (r6); none of these
   rejects every candidate shown, one veto row per sha, and a need whose
   every candidate is vetoed is no longer a rate question; the rejected
   thumbnails are ordered judge-passed first, then newest (r13).
   Presentation at
   card size for the current artifact — the presentation is part of the
   question (F4, F9). A need with no candidate on record is not a rate
   question: while it has a source left it is the machine's; exhausted,
   it is kind 2 (r7).
2. **Direction request** (exhausted subject: no source left and no
   unvetoed candidate awaiting a verdict, spec 3 §6 and r55): what was tried — phrases,
   sources, best candidates (judge-passed first, then each source's
   newest, newest first, five at most; r13), judge reasons — plus two
   actions: type a
   direction, or supply an artifact (a file pasted into the supply box,
   dropped on it or chosen with its picker, its bytes posted with the
   answer, at most 25 MB; or a URL, fetched by kind, imgfetch for
   pictures and audiofetch for recordings; r21; the
   bytes go through the media ingest path, a picture normalized and a
   recording conditioned (spec 4 §3), with a
   provenance row source=learner, origin the URL or the file's name, and
   an implicit use-this). The supply
   action also appears on every rating question about a picture or
   recording, not only here once exhausted (r16). A typed
   direction is recorded as a direction, not as a rating. A word's
   sentence need is a direction request once it is at the ask cap
   (spec 3 §5, r60) and no draft an ask counted there put to the judge
   has its sentence verdict pending in the unresolved judge batch; a
   scene-picture question on such a draft does not hold it (r19). What
   was tried is read from the
   asks the cap counts: the number that drafted, none of whose drafts
   was adopted with the word in it, then each no-fit answer's reason,
   newest first, with the newest reason shown beside the question;
   there are no best candidates. Beside what was tried, the question of
   a word whose Target wants more than one sentence (spec 1 r30) says how
   many adopted sentences fill it of how many it wants ("2 of 5"). A
   classifier Word's question names the
   nouns it counts, ids and meanings, as the drafting prompt does. Its
   typed direction reopens the word and is written on the word's line in
   the next drafting prompt as the learner's instruction (r18).
3. **Challenger comparison** (rubric change produced a candidate ranked
   above a learner-accepted artifact): side-by-side, keep or switch;
   never auto-switched.
4. **Re-ask with evidence** (StudyRecord contradiction): the original
   answer, the lapse evidence, re-rate.
5. **Check request** (r22): a run or a session puts an artifact to the
   learner -- the subject (a word id, a sentence text_sha, a pair id),
   the artifact (a picture or recording sha, or a pair's rendition) and
   a note saying what to look at -- as one row under the subject
   (`thai-syllabus check-request --deck D --subject S --sha X --note
   TEXT`). The question shows the note first, the artifact as a rate
   question shows it (a picture or a player with its deciding verdict; a
   rendition's members), and every compiled card of the subject that
   uses it. Actions: 1 unacceptable (the veto row a rate question's
   unacceptable-none writes on that sha, so the need is re-sourced) / 3
   acceptable / 4 good, each with an optional one-line note; no "use
   this". The answer is a learner rating row naming the request, which
   closes it. A request whose artifact is on no compiled card of its
   subject is stale: closed, not asked.
6. **Pronunciation ruling** (r24, spec 3 §6 r70): a blocking member of a
   blocked pair whose cure is `needs a ruling` (§3), one question per
   form. It shows the form, its gloss, the pairs it blocks (members'
   Thai and gloss), each distinct reading on record grouped by reading
   and naming the oracles that gave it, rendered in Paiboon romanization
   (thai-language.com's own Paiboon string where that reading came from
   it, otherwise rendered: unaspirated stops g, bp, dt and aspirated k,
   p, t; long vowels doubled; tone marked on the vowel, mid unmarked,
   low à, falling â, high á, rising ǎ; syllables hyphenated) with its
   IPA as a tooltip, the word's current-best recording, and the
   instruction to ask a Thai speaker. Actions: choose a reading, or
   "can't tell", with a note of who or what was consulted. The answer is
   one learner row under role `pronunciation-ruling`.

`n` on any question comments on its subject (r9): the row is the gallery
comment's shape anchored on the subject under card kind `question`,
carrying the question kind, the artifact kind, the subject kind and what
the question showed. Every question names its subject in words: a word's
Thai, id and meaning; a sentence's text and gloss; a pair's members;
never a sha (r9). The subject's comments, any card or question, are
listed under it.

Every answer appends one learner row (spec 3 §4's key; the finding
identity for waivers); the session shows a running count against the
budget and can be closed at any point with nothing lost.

## 2. Server

One process: `thai-syllabus review --deck DIR [--port 8877]`. Reads
Syllabus state, the cache (via AssessmentReader), and media/objects;
writes only via RecordWriter appends. Port 8877 (8765 is
scripts/proof_gallery.py's), bound to the address providers.yaml
`review: {host}` names, default 127.0.0.1 (r21). Endpoints: / (app),
/api/queue, /api/cards, /api/answer (POST), /api/supply (POST),
/api/note (POST), /api/veto (POST), /api/drill (POST), /media/SHA,
/stats. No external resources; inline CSS/JS; keyboard-first (1-4 rate, n comment, arrows navigate, g gloss, s
stats; the strike is a button, not a key). localStorage for
UI conveniences only (position, mode, gloss toggle); nothing of record
lives in the browser.

## 3. Stats

Per-session: answered/queued, per-confusion drill accuracy, counts of
exhausted subjects remaining (no source left and no unvetoed candidate
awaiting a verdict). Per-deck: current-best coverage per need,
learner-rated good/acceptable/unacceptable counts, RunReport history
with every field of spec 3 §7 (the comment counts, r10; `covered_new`
and the spend per newly covered need, r11: the run's judge plus
illustrator spend over `covered_new`, empty when nothing was covered,
derived by the screen, not stored). The
per-subject screen lists excluded candidates with the reason and the
subject's card-level flags (spec 4 §4). Every derivation the screen
shows (current-best, exhausted, queue, coverage) comes from the same
wired media index and parameters the run uses; the screen computes none.

Per-deck, the stats also list each blocked pair (r23): a pairs.yaml pair
outside the usable pairs (spec 1 §4, `pair/pronunciation-settled` and
`pair/exact-confusion`), with its id, its confusion, its members (Thai
and gloss), each finding blocking it with the finding's evidence, and
its cure, the first of these that holds:
- `replaced by <pairs>`: a usable pair for the same confusion was
  adopted after it (later in pairs.yaml), or the confusion's pair need
  is met by usable pairs without it, which are then named;
- `awaiting evidence from <families>`: a dictionary (Wiktionary,
  thai-language.com; spec 3 §3) has no answer on record for a blocking
  member's form, so that family's reading can still arrive (a phrase is
  never looked up); a blocking member is an unsettled or dissenting one,
  and every member of a pair blocked by `pair/exact-confusion`;
- `needs a ruling`: otherwise -- the evidence is all in and a member
  stays unsettled, or its spoken witness dissents, or the settled
  readings have left the pair's contrast.
The list is derived from the record on every request, never stored.

## 4. Explicitly out

- No editing of curated data (words, targets) — hand-edit the YAML.
- No judge invocation from the screen (the run pays; the screen reads).
- No auth: whoever can reach the address it is bound to (§2, localhost by
  default) can use it.
- No mobile packaging; the phone surface is Anki itself (ReviewNote,
  flags), imported per spec 4.
- No unstriking a reading (r10): a strike is one-way from the screen —
  it appends a veto row, and nothing on the screen retracts one.
