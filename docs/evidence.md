# Revision evidence

The evidence behind the revisions of the documents under docs/ that cite
it, and behind principle F2: what was measured, observed or decided that
led to them. A revision log's line names its entry here by document and
revision, as in "Evidence: docs/evidence.md (spec 1 r12)"; the process
is in docs/principles.md, Revision process. An entry records what held
when its revision was made, so a figure may differ from the deck's
present state. The sound-stage design some entries cite is a working
document outside the repo; what an entry takes from it is stated in the
entry.

## Principles (docs/principles.md)

- F2: every word Wyner lists in two of his 27 categories is a different
  sense, so one category per sense holds. Categories are a selection
  checklist and not a study order: Wyner and the Fluent Forever app both
  avoid category-grouped study, and semantic sets took about 35% more
  repetitions, strongest for beginner adults (Tinkham 1993, 1997; Waring
  1997; Erten & Tekin 2008; Papathanasiou 2009); thematic scenario
  clusters are the exception.
- r4: 15 adopted sentences whose every recording exceeded the duration
  cap sat in the deck with no path to a recording.
- r5: Thai speakers spell with the names (กอ ไก่ "gɔɔ gài", the name of
  ก), so a learner who cannot say them cannot ask how a word is spelled;
  the sound-stage design's step 7 makes every grapheme's recited name a
  Word.
- r6: the learner drills pronunciation from audio (text-to-speech
  synthesizes from the Thai script, a Forvo recording is a native
  speaker), so the stored transcription never reaches the ear: it is
  reference on a card back that always carries audio. Pair validity is
  computed from the members' readings, so only minimal-pair members need
  corroboration.
- r7: since spec 1 r25, 416 of 424 sentences serve a productive Target,
  so the male-voice rule would have made every future sentence recording
  male (94 of 413 were female); the learner must also recognize female
  speakers, and a sentence marked for the learner's own sex is voiced
  male by its marking.
- r8: the script-timing studies: an unfamiliar script shown while words
  are learned inhibited acquisition of hard contrasts (Arabic script
  against no orthography, Mathieu 2016, Second Language Research 32(2);
  any written input, n = 114, persisting to high proficiency, Shepperd,
  Hellmuth & Roberts 2026, Studies in Second Language Acquisition), and
  a wholly new script beat familiar letters with incongruent values
  (Zhuyin 0.925 against Pinyin 0.683 on incongruent items, Hayes-Harb &
  Cheng 2016, Frontiers in Psychology 7:785); Wyner's own order puts ear
  training before the alphabet and the alphabet before words, and he
  does not claim the script helps listening (Fluent Forever, 2014, ch.
  3; blog "Learn Thai", 2013); no study varies when a script is
  introduced, so reading opens on a signal, not a word count; on the
  live deck every picture word touches the tone and length confusions
  and 100/187/489 touch 0/1/2+ segmental ones.

## Architecture (docs/architecture.md)

- r6: the AnkiConnect harvest read only reviews newer than the newest
  held and missed late-synced phone reviews; harvest and import needed
  Anki open on a Mac that is not always on; a harvest made 7,564
  per-card getDecks backend calls.
- r7: the stored readings were one engine's output under a curator's
  label: every sampled `curated_exception` reading (80/80) equalled
  thaig2p's, the weakest oracle (table below), and `curated_exception`
  was never revisited; adjudication tested the judge against each oracle
  and never the oracles' agreement, so ฤดูใบไม้ผลิ, พลาสติก and
  น้ำแข็งเปล่า stayed disputed with two oracles agreeing; the family fit
  that replaces it is a Dawid–Skene fit with one accuracy per error
  family per feature, a family reporting its most accurate member
  present and not a vote of its members. Family accuracy on segments,
  length and tone: Wiktionary (with thaig2p) 0.948, 0.940, 0.946; the
  spelling rules (tltk, the rule tone engine, the judge) 0.995, 0.958,
  0.990; thai-language.com 0.995, 0.981, 0.993. Per oracle, over 897
  word forms, each scored where the other families agree:

  | oracle | segments | length | tone |
  |---|---|---|---|
  | Wiktionary | 1.000 | 0.967 | 0.995 |
  | thai-language.com | 0.998 | 0.991 | 0.997 |
  | tltk | 1.000 | 0.971 | 0.998 |
  | LLM judge (spelling-rule rubric) | 1.000 | 0.974 | 1.000 |
  | rule tone engine | | | 1.000 |
  | thaig2p v1 | 0.927 | 0.922 | 0.938 |
  | thaig2p v2.0 | 0.948 | 0.927 | 0.946 |

## Spec 1, domain core

- r12: 253 sentences use 669 words, 452 of them once.
- r14: the sound-stage design's ruling 2 (about 55 pairs over 24
  confusions, weight-proportional).
- r15: word pictures cover 751 of 766 judged subjects (854 have a need),
  scenes 220 of 377; the residue (157 scenes, about 100 words) is what
  the illustrator (spec 3 r34) is for, and coverage, not the
  per-candidate pass rate, is the figure that says whether it works.
- r16: curated's cross-file rule refuses a word with a
  picture-introduced Target and no category, so the design's "no
  category" could not be built; and the rule would otherwise hand the
  drafter 84 Targets no sentence can fill -- a recited name is learned
  from the chart cell and its own recording (F6, the sound-stage
  design's step 7).
- r17: no backend ever answered the retired role -- it named a need
  nothing served.
- r18: the audio argument and pair validity: as principles r6. On the
  live deck this unblocked 140 targeted words, 103 of which had no
  pronunciation on record at all.
- r20: the three final-place confusions were declared on `consonant`,
  whose value is the onset, and the sounds were written with the
  unreleased diacritic the engines never store (`p̚`/`t̚`/`k̚`;
  `engines._CODAS` is bare `p`/`t`/`k`), so no pair could ever be exact
  for them on either count.
- r21: coverage/confusions reads one pair and one speaker per confusion
  and cannot say whether the stage is built (25 confusions want 55
  pairs; 13 full at the first search).
- r22: spec 3 r48; a confusion "covered" by one pair's rendition hid its
  other pairs, 7 of 30 unsourced on the live deck.
- r23: 68 of 68 corroborated diphthong syllables on the live deck were
  `short`, an artifact of thaig2p emitting the diphthong with no length
  mark and the tltk converter overriding tltk's own `iːa`; 37 of the 57
  disputed words were judge verdicts that differed from the engines on
  diphthong length alone.
- r24: order() appended every sentence after every word Target, so no
  sentence card reached the learner until all ~900 word cards had been
  introduced; the principle (F8) is a sentence after its words.
- r25: 620 of 650 drafts refused as filling no open Target used an open
  productive word that was not their last word in order; with spec 1 r24
  dealing a sentence after its last word, every word it uses is known
  when its cards arrive.
- r26: under r25 the live deck compiled 1,425 Cloze cards, 96 on the
  male "I" and 33 on "good", median 2 per word; 761 at three per word.
- r27: ดิฉัน ("I", female polite) derived a productive Target that no
  sentence can fill, since a productive fill needs a marking that admits
  the learner.
- r28: every draft was learner_voice, so the three receptive Targets on
  female-marked words (ดิฉัน, ค่ะ, คะ) had 32 drafts and none could
  pass.
- r29: as spec 4 r12; words sharing a spelling compile one Listening,
  Reading and Spelling set, each member keeping its Production card
  (docs/specs/4-anki-boundary.md).
- r30: a sentence-introduced word has no card of its own, and none of
  the 424 adopted sentences used ไม่ (not), มี (have), เป็น (be), จะ
  (will), ได้ (can) or แล้ว (already).
- r31: the last 8 open Targets' 23 drafts each paired the Target with a
  word (มาก "very", ไม่ "not", แล้ว "already") met only by a
  later-placed sentence, and were refused as introducing two words while
  the prompt offered the word.
- r32: principles r8 (F1, F6, F8, E1); on the live deck every picture
  word touches the tone and length confusions (776 of 776) and
  100/187/489 touch 0/1/2+ segmental ones; the sounds block put 42
  graphemes and their 84 name-word Targets ahead of every vocabulary
  word; two adopted sentences used only the first 50 picture words.
- r33: two Chirp3-HD pair clips, จะ "will" and ไป "go", were 0.26 s
  peaking at −39.5/−38.6 dBFS and passed the duration-only check with
  floor 0.2 s; 15 Forvo clips peaked −25 to −33 dB; at peak−40 the
  shortest trimmed real clip was 0.232 s; under VAD the two silent clips
  scored 0.046 and 0.059, a flat Forvo clip 0.103, every other of the
  deck's 2,696 clips 0.31 or more (2,690 at 0.73 or more); a peak floor
  would have had 3 dB of margin (silent −39.5/−38.6 dBFS, quietest real
  −33.3); a floor-relative spread (p95 − p10 frame energy) put the
  silent clips at 34–37 dB, because they start with digital zero, and 63
  real clips under 15 dB; under the −1.5 dBTP ceiling 93% of the trimmed
  clips reached −20 LUFS by linear gain and 32% −16.
- r34: as architecture r7; 810 of 897 forms settle at posterior 0.99 on
  the whole reading, and nearly every cross-family split is spoken
  against spelled, where two of three families share the spelling bias
  and no fit can see it (about 40 forms, 31 on length and 13 on tone,
  where the fit overrules Wiktionary); so the spoken witness's dissent
  is its own test (37 forms dissent on a copy of the deck's record),
  ส้อม ("fork") a pair member among the dissenting forms.
- r35: a member's reading changes as evidence arrives, and two adopted
  pairs had drifted: สี่/สีเหลือง ("four"/"yellow") was adopted on a
  truncated one-syllable reading of สีเหลือง, and ส้ม/ส้อม
  ("orange"/"fork") is exact only under ส้อม's spoken form; r19's
  premise (MinimalPair.create refuses it, so loaded data never violates
  it) held only while readings were fixed.
- r36: as errors, one unsettled pair member closed the gate and stopped
  every automatic compile and import, the pacer's included; 4 of the
  live deck's 55 pairs block.
- r37: a keyword that only contains its sign can teach another vowel:
  วัว "cow" contains ั but reads ua, and เมา "drunk" contains เ but
  reads aw; a keyword's reading can drift as evidence arrives, which as
  an error would close the gate as r36 found for pairs. The 22 signs
  each have deck words carrying their sound; data/thai_vowels.yaml names
  the keyword chosen for each.
- r38: a learner reads vowels such as เ◌ีย and ◌ัว as units, and the
  deck's words use them: settled deck words spelled with the form and
  carrying its sound number 59 for ◌อ, 24 เ◌า, 16 เ◌ีย and 14 ◌ัว, and
  none for เ◌ะ, เ◌ียะ, เ◌ือะ and ◌ัวะ (a shape match over a copy of the
  deck's record).

## Spec 2, durable state

- r13: the screen was stopped three times in one day to make way for a
  run and an import while the user was reviewing; every image and audio
  on the open page broke and the notes typed meanwhile were lost.
- r17: the sound stage's 42 adoptable consonants carry 42 Grapheme rows,
  42 recited-name Words with two Targets each and the keyword Words the
  vocabulary lacks; proposing each by hand is the work the run exists to
  do.
- r19: eleven of the live deck's seventeen looped pronunciations (the
  commit's count; the repo's `phonology.is_degenerate` finds 13 among
  the stored readings, 12 of them `curated_exception`) arrived this way
  -- migrate labelled every parsed old-deck IPA `curated_exception`, the
  one corroboration the adjudication pass never revisits, so a decoder
  loop became the curator's own ruling and nothing could correct it.
- r20: spec 4 r9 gives each productive Target a sentence fills its own
  Cloze note.
- r21: principles r8 (F1) gates a word's reading on its segmental
  confusions; the study table held 12 rows, none on a pair, so every
  confusion was unstable.
- r23: as architecture r7; on the live deck the settlement kept 804
  stored readings and replaced 108: 62 broken segments or syllable
  counts, 46 a length or tone, mostly a spoken reading replaced by the
  spelled one; with the engines on the record, deriving every reading at
  load costs load_syllabus about 3 s cold on a copy of the deck (0.9 s
  before) and never loads torch.
- r24: a drifted pair kept its row in pairs.yaml after a replacement
  was adopted, and the Guard's sanity check counted no pairs.yaml rows,
  so a removal from it went unchecked.

## Spec 3, ports and run

- r23: the run cycles before r23: ผม's male Forvo recording unranked
  under its second subject (a url-keyed fetch shared by two subjects
  appended a provide row under the first only, so ผม, "I" for a male
  speaker and also "hair", has its mp3 under "hair"), the 27 download
  refusals with no limit row (Forvo's daily limit counts mp3 downloads,
  and the audio url serves the limit message as JSON in place of audio),
  and 15 three-clause sentences whose every recording was over the flat
  5 s cap of the time.
- r24: the run cycles before r24 (an ask handing 36 classifier targets of
  40 drafted 2 sentences; scene queries were whole glosses, 336 of 1,405
  candidates passing; 20 refusals for `ๆ` as an id and a guessed
  unsuffixed id).
- r25: a resolve (101 fit verdicts on 21 exhausted words judged against
  phrases they were not searched for, 1 pass; all 45 open word-picture
  needs exhausted under gloss queries with an unsearched phrase; the r24
  and r24b cycles attempted picture needs on the fallback because no
  phrase ask had answered yet).
- r26: two run cycles, one challenge page each from Openverse, 495 of
  575 needs deferred behind it; 168 anonymous requests in one hour, 28
  in the minute before the first challenge.
- r27: before the cap, adopted sentences filled a median of 5 Targets,
  83 of 318 seven or more; "my wife bought a dress, a skirt, a bra, and
  underwear; I bought a shirt" filled six.
- r28: 246 of 824 words disputed; E4 blocked their cards; the pair search
  needs corroborated members.
- r29: the first adjudication cycle left 205 of 246 words disputed and
  the count was visible only in the run log.
- r30: rating a sentence's scene picture offered no way to say the
  sentence itself was bad, and a gallery note went nowhere.
- r31: eight drafted phrases from open needs, five hits each from
  Pexels, Pixabay, Unsplash, Flickr (CC) and Brave, gave 7 passes in 172
  through the deck's judge; the failures cited a missing clause (hot
  water poured into a teacup with sugar beside it failed "one lump"; a
  scabbed cut failed "bright red").
- r32: in r31's measurement Brave passed 5 of 36, Pexels 2 of 40 and the
  rest none; Brave alone found literal composites.
- r33: r31's wording still judged depiction (355 scene candidates
  re-asked under it); the criterion the user set is the ease and
  direction of the association, not the presence of the sentence's
  elements; the record holds 5,200 word-picture and 2,602 scene
  candidate pairs, all stale under a new rubric; and scene fit questions
  had no prompt of their own, so they were asked through the generic
  params dump.
- r34: spec 1 r15's coverage figures; on the eight hardest scene queries
  the corpora passed 5 to 14 percent per candidate; some cues (pointing
  into the distance, a calendar with two days back marked) live in no
  stock corpus.
- r35: of 157 uncovered scenes, 129 held a suggestion newer than their
  last search and 70 had every free source tried; the loop judge →
  better phrase → search broke exactly when the judge had learned what
  to look for.
- r36: the drafter composed the phrase from the sentence gloss and never
  saw the target word, so it searched for the topic, not the cue; Flickr
  ANDs every word over title, description and tags, so a long phrase
  starves it.
- r37: a run had Pexels dead on a challenge page, Openverse timed out
  and Wikimedia throttled; every remaining picture need stalled at
  Wikimedia (budgeted 83 of 84) and Brave and the illustrator were never
  asked.
- r38: Pexels's Cloudflare front challenges on the query string's
  punctuation, not the egress -- the same 25-word query passes without
  its commas and is challenged with them, and a challenged need was
  challenged again through the proxy; Openverse ANDs every term and
  answered nothing to 23 of 23 asks under long suggestions; since r35 a
  suggestion stays the query for every source, and r33's prompt asked
  for a picture description: 3,997 suggestions since, median 17 words,
  645 with quotes. The Openverse token request had timed out once per
  run and each time cost Openverse the run, though 12 of 12 probes
  succeed in about 3 s.
- r39: the one-source-per-pass shape with a batch per pass needs up to
  six passes to reach the illustrator; the earlier stop rule ended an
  invocation after a pass whose sources all answered nothing; the
  Batches API has no completion signal; eleven measured batches took a
  median of about 10 minutes, the longest 188, and size does not predict
  duration.
- r40: the live deck had 0 graphemes and E1 was satisfied vacuously --
  734 word Reading cards compiled for a learner who could not read; the
  inventory is fixed knowledge, so adoption is mechanical and free, and
  one pass takes all of it.
- r41: F6's grapheme card shows the keyword's picture, and the recited
  name's Production card needs a cue of its own -- the alphabet chart
  every Thai child learns from is that cue, and it is composed from
  artifacts the deck already holds, so searching a corpus for it would
  be spending money on the wrong picture.
- r42: the roster listed `grapheme-keyword` as a need for which no
  Source and no per-run pass existed, so every grapheme's keyword sat in
  `unserved` for ever and the 42 adopted rows would have put 42
  permanent non-needs there; the keyword is a Word, and a Word's picture
  is a solved problem.
- r43: on 40 then-disputed words the share of verdicts matching an
  engine was 5% for Sonnet 5 without thinking, 34% for Sonnet with
  thinking and 47% for Opus with thinking, at about $0.015 a word; vowel
  length against thaig2p is the dominant remaining mismatch. Thinking on
  every picture verdict would multiply the cost for no measured gain.
- r44: thaig2p's decoder looped on the live deck, reading ภาพวาด (four
  consonant letters) as eleven syllables and ษอ ฤๅษี as eleven;
  seventeen deck words (the commit's count; `phonology.is_degenerate`
  finds 13 among the stored readings) carried a looped pronunciation,
  two of them minted by r40's own adoption pass (`name-chain`,
  `name-hermit`). On the deck's 890 words neither check (more syllables
  than the form has consonant letters; the same syllable three times
  over) fires on a sound word, and ๆ reduplication or ตุ๊กตุ๊ก
  legitimately give exactly two identical syllables.
- r45: with one segmental oracle the run logged `adjudication: 141 of
  141 verdicts not corroborated by an engine` on five consecutive
  cycles, having paid for every verdict; 78 of the 140 stuck verdicts
  matched tltk at no further judge cost. tltk converts 888 of the deck's
  890 words (803 without the consonant-cluster merge thaig2p's converter
  already makes; the last two are `th2ipa` raising on the phrases ธอ ธง
  and ฝอ ฝา). The engines fail in opposite directions -- thaig2p loops,
  tltk truncates ชานมไข่มุก from five syllables to two -- so agreement
  is the evidence, not either engine alone. The deck stored a `ʔ` coda
  in 19 of 1456 syllables; 16 are the convention and 3 hid a lost coda
  (เอี๊ยม is `ʔiam`, ซีอิ๊ว `siː.ʔiw`, รถกระบะ `rot.kra.ba`).
- r46: after 41 keyword pictures changed to the illustrator's, 26 chart
  cells stayed current with the corpus photo the keyword no longer had,
  contradicting F6a, and nothing on the record could reopen them.
- r47: the vocabulary alone fills 3 of 61 wanted pairs same-speaker, 28
  with any Forvo recordings and 61 with TTS, so recordability is a
  preference and the frequency list the pool; the three `final:place-*`
  confusions, moved under the domain's new `final` dimension (spec 1
  r20), could form no pair before it existed.
- r48: on 30 adopted pairs, 23 lacked a rendition, 16 had an open need
  and the rule saw 2 -- a confusion "covered" by one pair's rendition
  hid its others and the provenance fallback counted two member
  recordings as a rendition; pick_voice is deterministic per pair, so a
  veto re-sourced the same bytes.
- r49: Forvo's word lookup ignores tone marks (a lookup of ห่า returns
  items recorded as หา, ห่า and ห้า), and each item names the word it
  records; 47 of 443 current Forvo word recordings played a different
  word (แม่/แม้, เขา/เข้า, หมอ/หม้อ) and 3 of 5 Forvo renditions played
  one clip for both members.
- r50: 57 words disputed on the live deck with every verdict on record
  and re-folded free each cycle; after the diphthong convention (spec 1
  r23) 20 remained, of which Wiktionary settled มกรา and พลาสติก for the
  judge, กระดูก, กระเทียม, กระจก, ประเทศ, หุง and ตอนนี้ for the
  engines, and read ชานมไข่มุก, which neither engine could; the four
  recited names งอ งู, ธอ ธง, บอ ใบไม้, สอ เสือ read correctly token by
  token and wrongly whole. Wiktionary has an entry for 795 of 897 deck
  forms (absent: letter-name phrases, transparent multi-word phrases,
  five loanwords).
- r51: the judge, following the sentence, read น้ำ and ได้ short where
  both engines and Wiktionary read them long (Wikipedia: náːm, dâːj) and
  read น้ำ short inside น้ำมะพร้าว where Wiktionary agrees; 7 of the 57
  disputed words.
- r52: the pronunciation role moves to Claude Opus 5.5 ($4/$20 per MTok
  against Opus 5's $5/$25), which rejects `thinking: disabled` and
  controls depth by effort alone with a default of `medium` where Opus
  5's was `high`; the role's 47% corroboration was measured at Opus 5's
  default, so the deck pins the role at `high`.
- r53: 41 of 410 adopted sentences exceeded 8 words (the longest 13, two
  clauses: "this morning I sip a cup of hot tea, in the afternoon I sip
  a cup of coffee"), 83 Targets filled by them alone; the learner found
  them daunting at the start of study.
- r55: a valid 8-word sentence whose synthesis ran 5.5 s failed the 5 s
  cap, exhausted its recording need and reached the learner as a
  question they could not answer; over 799 sentence clips the longest
  run 2.14 s at two words and 6.46 s at eight (1.07 s per word at most,
  short sentences highest because of fixed lead-in and tail).
- r56: under spec 1 r25 an ordinary four-word sentence filled four open
  productive Targets and was refused.
- r58: 19 of 23 judge failures among the drafts for the last 57 open
  Targets cited the female pronoun ดิฉัน ("I" for a female speaker)
  under the learner-voice rubric.
- r59: in targets.yaml order five classifiers took every introducible
  slot in the 20 asks before r59 and 47 Targets were never handed; the
  earliest function words alone offered a 79-word vocabulary; ทิศ
  (directions) was handed with none of its four nouns.
- r60: the cap counted only "nothing fits" answers (0 on record) while
  five classifiers were handed 11 to 37 times each; one run made 11
  cycles and adopted nothing; a direction reopened a word without its
  text reaching the drafter; 24 drafted texts on record paired ดิฉัน (I,
  female polite) with ผม (I, male), whose vocabulary line was untagged.
- r61: scene-picture judging is $31.05 of the $55.30 judged before r61,
  about $0.07 a sentence, against $0.003 to judge the sentence itself.
- r62: four texts for the open Targets came back in three asks each, the
  drafter never told.
- r63: the judge moves to the subscription for the sentence enrichment;
  the pronunciation role keeps Opus 5.5 at high; a run with
  `--backend-cap judge=0` made 7 verdicts.
- r64: the subscription exposes no scriptable quota except through a
  mod's usage() call, and the weekly window is several 5-hour windows
  deep, so spreading is the only way to spend it.
- r65: the text Cloze front shows the Thai sentence, so it waits for
  every word's reading (principles r8 E1) and the hearing stage needs a
  production card by ear; 18 of 55 pairs had pictures for both members,
  34 for one and 3 for none, since a member without a Target has no
  picture need; 2 adopted sentences used only the first 50 picture words,
  none of their Targets open; adopted sentences reached Anki only by a
  hand import.
- r66: as spec 1 r33: the two Chirp3-HD pair clips and the shortest
  trimmed real clip at peak−40.
- r67: as architecture r6, its first two clauses.
- r68: as architecture r7, the per-oracle and per-family accuracies
  included; errors are shared within a family (two thaig2p versions
  outvoted Wiktionary on เชฟ "chef"); thai-language.com's robots.txt
  asks a 10 s crawl delay, and a compound listed as a sense of its base
  word (การแสดง under แสดง) links to the base word's page, whose IPA is
  the base word's; before the implicit candidate one family alone could
  settle a pair member, since a form every reading agrees on had one
  candidate and posterior 1.0 however few families read it (with it, the
  14 forms only the spelling family reads stay below the 0.99 bar); the
  settlement runs at every load, and running the engines there would
  import torch on every load.
- r69: one fit over every form on record would make each load pay for
  the pair search's frequency pool (4,372 forms outside the live deck;
  about 6.7 s a fit, measured on a synthetic pool of that size), against
  about 2 to 5 s over the deck's ~900 forms.
- r70: as spec 5 r24; a ruling is the only cure for a spoken-dissent
  word, since no fit can see a bias two families share.
- r71: as spec 2 r24.
- r72: as spec 1 r37; every vowel-table row has a deck word as keyword,
  so no keyword search is needed (data/thai_vowels.yaml names each).
- r73: as spec 1 r38.
- r74: the usage probe's `rateLimits` can lack `five_hour`, since some
  plans have no such window and others keep it; the user decided it is
  optional.
- r75: the host stayed logged in to claude.ai only so that the deck's own
  calls could run, and an expired login failed every pacer tick at its
  probe until someone ran /login there.

## Spec 4, Anki boundary

- r8: the live collection (schema 18) failed the import before a note
  was read; 23 Production cards compiled with an empty front.
- r9: spec 1 r25 lets one sentence fill several productive Targets.
- r10: the Cloze front is the blanked sentence plus the picture, so a
  pictureless card does not say which word is wanted and two sentences
  differing only in the blanked word compile to one front.
- r11: under r9 each Cloze card was its own note, so Anki's sibling
  burying no longer separated a sentence's cards: 336 Listening cards
  were followed at once by a Cloze card on the same sentence and 225
  sentences dealt two to seven Cloze cards back to back, each front
  showing the words the others blank; 4 Cloze cards compiled with no
  audio on the back.
- r12: 29 of the 33 card/unique-front findings on the live deck were
  same-spelling Words (12 groups).
- r13: all four word cards were due in one block, so a word's Reading
  card followed its Listening card; the deck's first cards, the pair
  fronts, showed Thai script; the sounds block put 42 graphemes and 84
  name-word Targets ahead of every vocabulary word; only 18 of the 42
  keyword Words carried a Target, so a letter cannot ride its keyword's
  Reading card; Anki's import skips an existing (guid, ord), so it never
  re-dues a card.
- r14: on AnkiDroid the two pictures overflowed the screen, any tap
  revealed the back, and the back autoplayed only the other member
  beside "you heard" (audio inside FrontSide never autoplays).
- r15: as spec 1 r33: the two Chirp3-HD pair clips and the 15 Forvo
  clips' peaks.
- r16: as architecture r6.
- r17: under spec 1 r34 a form with no reading on record has no
  pronunciation, which compile assumed every Word had.
- r18: as spec 1 r36.
- r19: the import never removes or suspends a note, so a blocked pair's
  cards already in the collection kept coming up for review, drilling a
  contrast the readings no longer support; a re-import leaves card
  suspension and custom data alone but replaces an updated note's tags,
  so the mark lives on the card (measured, anki 26.8.1).
- r20: the pacer unsuspends a marked card whose note the blocked list
  no longer names, so a retired pair's cards would come back unless the
  list keeps its guids.
- r21: as spec 1 r37; a combining mark has no base of its own to sit
  on, and a blocked grapheme's card already in Anki would keep coming
  up unless the blocked list names it.
- r22: as spec 1 r38.

## Spec 5, feedback screen

- r5: notes typed while the server was down vanished silently; a note on
  a card carried no trace of which rendering it was about.
- r6: the first queue question (a scene need, no current picture) showed
  ten rejected thumbnails, a 1 to 4 scale and no Thai anywhere; the
  learner could not tell what was being asked.
- r7: a sentence recording need with one Forvo `nothing` and TTS untried
  reached the learner as a 1 to 4 question with nothing shown; the
  learner could not tell what was asked.
- r9: rating a sentence's scene picture offered no way to say the
  sentence itself was bad; `n` was inert in a session; a rate question
  named its subject by a sha; a Listening back read as sentence plus a
  stray word.
- r10: a reading the learner could not see or undo would make the
  comment channel a black box.
- r11: a drawn picture beside photographs is a different kind of
  evidence and the learner should know which one they are rating.
- r12: a drawing the deck composed from its own artifacts is a third
  kind of evidence beside a photograph and a generated image, and the
  learner rating it should know which one it is.
- r13: ออ อ่าง's rate question (its one candidate a judge-failed chart
  cell) was answered "none of these" three times and came back each
  time, the veto naming no sha and changing nothing; หนู's direction
  request offered the first five of 50+ candidates, the oldest corpus
  rejects, and never the illustration drawn to the learner's own
  direction.
- r14: the identity sha a rendition ranks by reached the page as a
  picture and rendered as a broken image with nothing to hear.
- r15: two supplies (`~/Downloads/…`, `file:/Users/…`) crashed the
  handler, the connection dropped, and the page reloaded the queue with
  no message; the learner retried by guesswork.
- r16: a learner who had vetted a generated picture for a sentence whose
  need still had sources could not give it.
- r17: a clip that failed an earlier duration window is asked again, and
  its need was shown as a question the learner cannot answer.
- r19: 6 of the 8 words at the cap were off the screen while a
  scene-picture batch was unresolved.
- r20: the gallery sorted notes by their first card's due and showed
  each note's cards in ord order, which spec 4 r13's per-kind dues no
  longer match (a word's Reading card 50 positions after its Listening
  card).
- r21: all 35 supplies before r21 were local paths, 34 from ~/Downloads
  on the Mac; with the deck and the review site on a server, a path
  names a file on the wrong machine.
- r22: an artifact that passed its checks never became a question, so
  three clips voice activity detection scored 0.31–0.47 could be put to
  the learner only in chat.
- r23: a blocked pair's findings named its rule but not what would clear
  it, so a pair needing a ruling would stay blocked unnoticed; 4 of the
  live deck's 55 pairs block.
- r24: a ruling needs a Thai speaker's ear and the learner reads no IPA,
  so the question offers the readings on record in Paiboon (the
  romanization thai-language.com writes) beside the word's recording;
  the acoustic witness that could have ruled instead missed the bar: on
  native Forvo word clips a hand-feature classifier read tone at 0.775
  (95% CI 0.71 to 0.83) and vowel length at 0.837 (0.78 to 0.88) per
  held-out form, below the weakest family on both (Praat pitch and
  intensity; 178 monosyllables all three families agree on, 207 clips,
  66 speakers; 10-fold cross-validation grouped by form).
