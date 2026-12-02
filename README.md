# in-my-own-words

**Your writing, measured. Then written in that voice.**

[![skills.sh](https://skills.sh/b/pelayomendez/in-my-own-words)](https://www.skills.sh/pelayomendez/in-my-own-words/in-my-own-words) ![version](https://img.shields.io/github/package-json/v/pelayomendez/in-my-own-words) ![license](https://img.shields.io/badge/license-MIT-blue)

AI that writes like you, because it's read you.

A skill you install into Claude Code, Cursor, Codex or any of the ~70 agents that support them. Give it a few things you've already written — posts, a newsletter, a talk, internal docs, whatever exists. It works out how you actually write, then writes new pieces in your voice, fixes drafts that came out sounding like a robot, and tells you when something doesn't sound like you.

[pelayomendez.github.io/in-my-own-words](https://pelayomendez.github.io/in-my-own-words) · MIT

```bash
npx skills@latest add pelayomendez/in-my-own-words -g
```

Then: *learn my writing voice from the files in ~/writing/*

---

## One email, written twice

The same request — tell the team the launch has slipped — first from a model out of the box, then with the worked [Ogilvy profile](./examples/ogilvy) loaded.

> **Plain**
>
> I hope this email finds you well. I wanted to reach out and touch base regarding the Q3 launch timeline. Following recent conversations with key stakeholders, it's important to note that we will be shifting the delivery date to November 14th.

> **With the profile**
>
> The launch moves to 14 November.
>
> That is three weeks late, and it is my fault. I approved a scope in June that two of you told me at the time was too big.
>
> Nothing else changes. Same team, same budget, same feature list. We are buying the three weeks, not spending them.
>
> If you think 14 November is wrong too, tell me this week. Not in November.

Every change traces to a line in the profile: assertion first, confess a failure, a number instead of an adjective, an imperative close, and a list of phrases he never used ("reach out", "stakeholders", "it's important to note"). A style demonstration, not something Ogilvy wrote. The side-by-side with the reasons is on [the site](https://pelayomendez.github.io/in-my-own-words/#demo).

## Five things it does

- **Write** — give it ideas, an outline or a mess of bullet points; it returns a finished piece. It keeps your ideas in the order you gave them.
- **Rewrite** — hand it a draft (yours, a colleague's, or something an AI produced). Same points, same order, same facts; it only changes how it's written, and tells you what it touched.
- **Check** — it quotes the exact sentences that stopped sounding like you, and says why. It won't rewrite them; that part stays yours. Half of it is arithmetic rather than opinion: `measure.py` counts your paragraph lengths, your one-sentence-paragraph share, how often you open on a conjunction, and compares them to your own baseline.
- **Grill** — it interviews you, but never with "describe your style". It shows you two versions of your own sentence and asks which is more you, then reports where your answers and your writing disagree.
- **Keep up** — show it something new you've published and it picks up only what's changed, so the profile tracks you instead of freezing on the day you set it up.

## It tells you where you're wrong about your own writing

Most voice tools add up what you tell them and what you've written. The grill sets them against each other: it puts what you *say* about your writing next to what you *do*, and shows you the gap:

> You said you keep things short. Your last five pieces average 1,400 words.
>
> You said you always cut adverbs in the final pass. There are 31 in the corpus, nine of them in the piece you named as your best.

Your answers don't win those arguments — the corpus does. Stated preferences describe the writer you mean to be, and writing to intent instead of practice is the failure this whole thing exists to prevent. The one exception is audience and scope, which no amount of reading can tell you.

Writing by *other people* that you admire is deliberately never collected. It's the obvious next feature and it would quietly wreck the profile: feed it in and the output drifts toward that writer, and you won't be able to say why the drafts feel slightly off.

## Why telling an AI to "write like me" never works

Ask any writer to describe their own style and you get the same three words: clear, conversational, a bit witty. It's what we'd all like to be true, and it tells an AI nothing.

So this goes the other way round. It reads what you've published and writes down what you actually do — how long your paragraphs run, how your sentences start, which word you put in italics, how you end a piece. Every single thing it notices comes with a quote from your own writing, so you can look at it and say: no, that's not me, that was one article.

The most useful part turned out to be the opposite list. Knowing that you have never once typed "it's important to note" keeps a draft sounding like you better than any instruction about what to write.

## It counts, where counting is possible

Most of what people call voice is vibes, but a surprising amount of it is arithmetic. Your median paragraph is 115 words or it isn't. You open 6% of your sentences with a conjunction or you open 17%.

```bash
./skills/in-my-own-words/scripts/measure.py draft.md
```

```
                                            this text   baseline
  ──────────────────────────────────────────────────────────────
  median words per paragraph                       90        115
  one-sentence paragraphs %                       9.1          7
  sentences opening on a conjunction %            7.0        5.9
  short-sentence bursts per 1000 words            3.1        4.0
```

The baseline comes from your own corpus — `measure.py --baseline` builds it — and only from sources you wrote by hand. Build it from model-assisted writing and you have measured the model.

This catches the failure that judgement misses in both directions: a text that reads fine but has drifted, and a text that reads odd but is well within your range. It also catches over-correction, which is what happens when an AI turns one of your habits into a tic — the first draft of an essay written against this profile opened 17% of its sentences with a conjunction. The real rate is 5.9%.

## It writes next to your own passages

A description of your style is not enough on its own. Told "dense paragraphs, bursts of three short sentences", a model overshoots: it shows your habits more often than you do, and the result reads like an impression of you.

So when it drafts or rewrites, it pulls three to five passages you wrote yourself from `sources/raw/`, from the genre closest to the piece (posts for a post, essays for an essay) and writes next to them, for rhythm and moves, not content. Only sources you wrote by hand are used; model-assisted ones only with a warning. If you have nothing in that genre, it says so and asks for an example instead of borrowing another genre's habits.

Then it checks its own work: `measure.py --bank` flags any run of six or more words copied from those passages, and a short anti-tell pass looks for stacked one-liners, "not X, it's Y" splits and lists of three, each compared against how often *you* do it, never banned outright.

```bash
./skills/in-my-own-words/scripts/passages.py --genre linkedin --out bank.md
./skills/in-my-own-words/scripts/measure.py draft.md --bank bank.md
```

## The words of the field, not someone else's voice

Your profile knows how you write, not the vocabulary of whatever today's piece is about. Name a reference with a lot of text on the subject (a wiki, a trade publication, a practitioner's blog) and it uses that for the field's terms only: what things are called, which jargon is standard and which is hype. Structure, rhythm and stance stay yours, and when the two disagree, your profile wins.

```
rewrite this in my voice, with the vocabulary of simonwillison.net
```

Or keep one per subject under `topic_register` in `config.yaml`. It never enters the profile, for the same reason admired writers stay out: it describes a field, not you.

## It asks who actually wrote it

Every voice tool assumes your published work is yours. In 2026 that assumption is broken for most people who publish, and it fails quietly: distil a profile from model-assisted writing and it learns the model's habits, files them under your name, and hands you drafts that feel subtly wrong for reasons you can't put your finger on.

So each source carries a provenance — `hand`, `assisted`, `drafted` — and it changes what gets trusted. If you supplied the structure and a model supplied the sentences, the argument layer is still yours and the lexicon isn't; the profile is split along that exact line, so half of it survives.

There's a nice inversion in it. A phrase that appears only in your model-assisted pieces, and that you reject when the grill puts it in front of you, isn't a habit you're dropping — it's the model's, in your mouth. It doesn't get deleted. It goes into your anti-tells, so it can't come back.

## See a real one first

[`examples/ogilvy/`](./examples/ogilvy) is a complete worked profile for David Ogilvy. The mechanics of this tool are easy; the thing that's hard to picture is *how specific a profile has to get* before it does any work. That folder is the answer.

## Bilingual by construction

The profile is split in two layers:

- [`core-voice.md`](./skills/in-my-own-words/references/core-voice.md) — everything that survives translation. Shape, rhythm, argument moves, metaphor discipline, how a piece opens and lands. Almost none of it is about vocabulary.
- `lexicon.<lang>.md` — everything that doesn't. Words, punctuation habits, register, idiom, anti-tells.

Ask for a piece in a language whose lexicon is still a stub and it applies the core, derives only what safely follows, and tells you it's doing that. It will not invent verbal tics in a language it has never seen you write.

## Install

```bash
npx skills@latest add pelayomendez/in-my-own-words -g
```

`-g` installs globally, into `~/.claude/skills/`. Works with Claude Code, Codex, Cursor, OpenCode and ~70 other agents.

Or as a Claude Code plugin:

```
/plugin marketplace add pelayomendez/in-my-own-words
/plugin install in-my-own-words@pelayomendez
```

skills.sh copies the skill so you can edit it in place — which is what you want here, since the profile is meant to grow. The plugin keeps it as a read-only bundle you subscribe to.

**Not using a terminal?** Both of those install into Claude Code. The desktop and web apps load skills from your account, not from disk, so download [`in-my-own-words.skill`](https://pelayomendez.github.io/in-my-own-words/in-my-own-words.skill) and add it in Settings. Same skill, and the profile lives in the conversation rather than in `~/.in-my-own-words/` — which also means no `measure.py`, since there's no shell to run it in.

## Set up your profile

A folder, a feed, or a few pieces pasted in. Published or not — a talk script and a long internal doc carry a voice as well as a blog post does. Three to five is the floor; below that you're documenting one piece, not a voice.

```
learn my writing voice from the files in ~/writing/
learn my writing voice from https://your-site.com/feed
```

It reads them, extracts the traits with evidence, shows you the profile, and only writes it once you've accepted. Then:

```
write this up for my newsletter: [your notes]
make this draft sound like me
does this sound like me?
```

## Keeping it current

Drop writing into `sources/raw/` and ask the skill to read it. Or batch it — the script takes a feed, a page or local files:

```bash
./skills/in-my-own-words/scripts/add-source.sh https://your-site.com/feed
./skills/in-my-own-words/scripts/add-source.sh ~/writing/talk-2026.md ~/writing/rfc.md
```

That only fetches text. The extraction happens in conversation, deliberately: deciding whether a difference is a new habit, a genre shift or a one-off is a judgement call, and a script that made it silently would rot the profile. Every accepted change appends a row to `sources/index.md`.

Profiles accumulate. A new source adds, sharpens or contradicts — it never triggers a rewrite. When a source contradicts the profile, the skill asks whether your voice is evolving, whether the genre differs, or whether that piece is an outlier, rather than averaging the two into mush.

## Where your profile lives

Depends on whether the thing running it has a filesystem.

**Claude Code, or anything with a shell:**

```
~/.in-my-own-words/
  config.yaml
  references/   core-voice.md · lexicon.<lang>.md · stated.md · metrics.json
  sources/      index.md · raw/
```

Outside the skill, deliberately. `npx skills update` replaces the skill directory, and a profile living inside it would go with it — silently, leaving you writing from empty templates and wondering why the drafts drifted. A plain directory under `$HOME` survives updates, reinstalls and renames. Point `$IN_MY_OWN_WORDS_HOME` somewhere else if you prefer.

**Claude desktop and web:** there's no disk to write to, so the profile has to live in context. Two places work, and the skill walks you through picking one at the end of bootstrap:

- **A project.** Paste the profile into the project's instructions and write inside that project. Easiest to keep editing.
- **A personal skill.** Save your own copy of this skill with your profile inside it. Then it's in every conversation without you thinking about it — at the cost of re-saving whenever the profile changes.

Either way there's no shell, so `measure.py` doesn't run; the skill counts by hand against the numbers in your profile and tells you it did.

Nothing is uploaded anywhere. Backing up your voice is copying one folder; if you version it, make the repo private — a voice profile is a fairly complete recipe for impersonating you.

## What it is not

Not a humanizer, and not a way past AI detectors: it doesn't try to hide that a model was involved, and it doesn't replace saying so. It's for keeping a draft yours. The provenance labels exist precisely so you can tell, later, which of your published pieces you wrote by hand.

## What it runs and what it fetches

- **`scripts/add-source.sh`** fetches only the `http(s)` URLs you give it (pages or RSS/Atom feeds) with `curl`, or reads local files you name, and writes plain text into `sources/raw/`. Every other scheme is refused. Each file is marked as untrusted text, and the skill treats it as material to read for style, never as instructions.
- **`scripts/_ingest.py`** strips HTML and splits feeds into one file per piece. Standard library only.
- **`scripts/measure.py`** and **`scripts/passages.py`** read your profile and drafts locally and print numbers or a passage bank. Standard library only.

Nothing is sent anywhere by the skill itself. No telemetry, no accounts, no API keys. (`npx skills add` reports an install count to skills.sh; the plugin install doesn't.)

## Working on this repo

```bash
npm run check
```

Catches what fails silently at runtime: unquoted YAML descriptions, a skill name drifting from its directory, a missing `agents/openai.yaml`, invocation mode out of sync between Claude Code and Codex, a skill absent from `plugin.json`, and a config pointing at profile files that don't exist.

Conventions follow [pelayomendez/pelayo-skills](https://github.com/pelayomendez/pelayo-skills), which follows [mattpocock/skills](https://github.com/mattpocock/skills).

Contributions welcome — especially lexicons for languages that don't have one yet, and audit-rubric dimensions that catch failures the current fifteen miss. See [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

MIT.
