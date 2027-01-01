---
type: guide
project: world-geology
updated: 2026-11-22
---

# Working with Claude on the Vale: user guide

Everything about using Claude for the Vale geology work. For the one-page version, see [[world-geology.quickstart]].

> [!tip] The short version
> Open **one chat at a time**. Type `start` for the first chat of a session, then `continue` for each new chat. Type `checkpoint` before you close a chat, and type `Run the session-end ritual` when you're done for the day.

---

## 1. Where everything lives

Claude works across two vaults. **Claude-HQ** holds the instructions and the project's memory. **The Red Maw of Doom** holds your Vale material.

```mermaid
flowchart LR
    subgraph HQ["Claude-HQ (instructions and memory)"]
        I["Instructions<br/>how Claude works here"]
        P["Persona<br/>Landscape Consultant"]
        S["State<br/>where the work stands"]
        B["Board<br/>bigger pieces of work"]
        D["Decisions"]
        X["Inbox<br/>questions for you"]
        L["Daily log"]
    end
    subgraph RM["The Red Maw of Doom (your material)"]
        V["Mapping<br/>notes, maps, height maps, audit kit"]
    end
    C(("Claude"))
    C -- reads first --> HQ
    C -- reads and writes Vale files --> RM
```

| What | Where |
|---|---|
| Your notes, maps and height maps | `Mapping/` in the Red Maw vault |
| How Claude works on this project | [[world-geology.instructions]] |
| The Landscape Consultant persona | [[landscape-consultant]] |
| Where the work stands | [[world-geology.state]] |
| Bigger pieces of work | [[world-geology.board]] |
| Saved prompts | `prompts/` in this folder |
| Handovers between chats | `handovers/` in this folder |
| The old persona (not used) | `archive/` in this folder |

---

## 2. A typical session

A session is a few hours of work, spread across several short chats. You decide when to switch chats.

```mermaid
flowchart TD
    A["Open Claude Desktop<br/>connect both folders"] --> B["New chat: type <b>start</b>"]
    B --> C["Claude gives a 3-line brief"]
    C --> W["Work with Claude"]
    W --> K["Type <b>checkpoint</b>"]
    K --> Q{"More to do?"}
    Q -- yes --> N["New chat: type <b>continue</b>"]
    N --> W
    Q -- "done for today" --> R["Type <b>Run the session-end ritual</b>"]
```

> [!info] Why short chats?
> Every new chat has to read a few files to get its bearings (its "boot"). Claude keeps that reading small: about 1,500 words for `start` and about 600 for `continue`. That's why it's fine to switch chats often.

---

## 3. Main thread and side chats

The **main thread** is the main line of work. Each chat carries on from the last one. **Side chats** are one-offs: they do a single job and never change where the main thread stands.

```mermaid
flowchart LR
    S1["start"] --> M1["continue"] --> M2["continue"] --> E["session-end ritual"]
    M1 -.-> T["task: your prompt"]
    M1 -.-> PR["prompt: saved-name"]
    M2 -.-> H["handover: file"]
    classDef side fill:#f6f0e0,stroke:#b08d3c
    class T,PR,H side
```

Solid line: the main thread. Dotted: side chats.

---

## 4. The commands

Type these as the first message of a chat (or at the end, for the leaving commands).

| You want to… | Type | Kind |
|---|---|---|
| Begin a session | `start` | main |
| Carry on in a new chat | `continue` | main |
| Do a one-off with your own prompt | `task: <your prompt>` | side |
| Keep that prompt for later | `save this prompt as <name>` | side |
| Run a saved prompt | `prompt: <name>` | side |
| Start from a handover | `handover: [[file]]` | side |
| Audit the science (section 8) | `task: run the science-plausibility audit` | side |
| Leave instructions for the next chat | `handover for: <what it should do>` | leaving |
| Save progress before switching | `checkpoint` | leaving |
| Finish the day | `Run the session-end ritual` | leaving |

**Examples**
- `task: write map notes for the gorge funnel, from the gorge head to B`
- `save this prompt as gorge-notes`, then later `prompt: gorge-notes`
- `handover for: draft a drought timeline for the vale floor`

> [!note] Your prompt wins
> In a `task:` chat, your prompt overrides the project instructions where they conflict. It never overrides the LAWS or the limits on what Claude may change.

---

## 5. Handing work to the next chat

Use a handover when the next chat needs specific context that isn't in the state file, such as a side job you've set up.

```mermaid
sequenceDiagram
    participant You
    participant Chat1 as This chat
    participant HQ as Claude-HQ
    participant Chat2 as Next chat
    You->>Chat1: handover for: draft the drought timeline
    Chat1->>HQ: writes a short handover file
    Chat1-->>You: "handover: [[2026-11-23-...]]"
    You->>Chat2: paste that line
    Chat2->>HQ: reads the handover
    Chat2-->>You: does the job
    Chat2->>HQ: marks the handover "used"
```

---

## 6. Talking to the Landscape Consultant

In this project Claude acts as a **landscape consultant**: geology, landforms, climate, rivers, soils and ecology. It works by real-world science.

- **It follows your lead.** It answers what you bring and won't push its own plans. Ask "what should I work on next?" if you want its view.
- **It flags problems.** It tells you whether a feature is *impossible* or *possible but unlikely*, and why.
- **It keeps pressing impossible features** until you reply with one of these:

| You say | What happens |
|---|---|
| `move on` | It accepts your choice and drops the concern |
| `address later` | It stops, and gives you an "Open concern" line to paste into your notes |
| "it's magical" | It accepts the magic and applies real science to everything around it |

- **It labels certainty** as established, plausible or uncertain, and names real-world places you can look up.
- **On request** it writes map notes, explains how a feature formed, or drafts drought timelines.

> [!warning] The campaign premise stays quiet
> Claude knows the drought, the gnoll horde and the Yeenoghu cult, but won't bring any of them up until you do.

---

## 7. When Claude needs you

Claude doesn't wait in the chat for answers. It leaves **inbox items** in `Claude-HQ/10-inbox/`.

```mermaid
flowchart LR
    C["Claude has a question"] --> I["Inbox item"]
    I --> Y["You tick an option<br/>or write on the Answer line"]
    Y --> D["You tick <b>done</b>"]
    D --> N["Next <b>start</b>: Claude picks it up"]
```

Approvals work the same way: tick Approve, Changes or Reject.

---

## 8. Auditing the science (the science Inquisitor)

The **science Inquisitor** ([[science-plausibility.charter]]) is a separate, adversarial check on the Vale work. It plays a hostile physical scientist: it assumes nothing is right until real-world geology, landforms, rivers and climate support it. It **only reports**. It never fixes anything (Law 7).

**What it checks:** your Vale geology notes and the built height maps and maps in `Mapping/`, against the fixed facts in the audit kit's `HANDOVER.md` §3. It checks the known weaknesses in §5 first. It ignores the build scripts, ecology, and anything about the game or story.

### Running an audit
It only runs when you ask. Start a **side chat** with:

| You want… | Type |
|---|---|
| An audit (the first is always full; later ones read only what changed) | `task: run the science-plausibility audit` |
| A full re-read of everything | `task: run the science-plausibility audit, full` |

To analyse the full height maps, Claude loads a **copy** into its own workspace and never changes the originals. (This needs your approval of [[2026-11-22-world-geology-approve-full-dem-audit]]. Until you approve it, the audit reads previews, READMEs and `data/` only.)

### What you get back
```mermaid
flowchart LR
    T["task: run the<br/>science-plausibility audit"] --> R["Report in<br/>40-order/reports/"]
    R --> I["One <b>review</b> inbox item"]
    I --> Y["You tick accept, dismiss<br/>or later per finding"]
    Y --> F["Accepted fixes are done<br/>in normal work, not by the Inquisitor"]
    F --> A["Next audit re-scores<br/>and checks the fixes"]
```

- **The report** is named `YYYY-MM-DD-science-plausibility-world-geology.md`. It has a 3-line summary, a score for each criterion and a list of findings.
- **The score** is out of 100: five criteria (consistency with the fixed facts, geological setting, landforms, rivers and drainage, climate), each scored 0–4 and worth 20 points. A criterion it can't check is left blank and the total drops by 20. The scoring rules are in [[science-plausibility.rubric]].
- **Each finding** has an ID such as `WG-SP-003` and a severity:

| Severity | Means |
|---|---|
| `high` | **Impossible**: couldn't form as built. Gives the physical reason and the nearest real-world version |
| `med` | **Possible but unlikely**: names the conditions it would need |
| `low` | Two of your sources contradict each other, with no physical problem |

  Each also comes with certainty labels (established, plausible or uncertain), any assumption it had to make, and a `patch:` line giving the smallest fix. It never redesigns the world.
- **Acting on findings:** tick accept, dismiss or later in the review item. To fix an accepted finding, ask for it as ordinary work, e.g. `task: fix WG-SP-003`. A finding gets ticked in the report once it's done, and the next audit re-scores against the same rubric so you can see the trend.

> [!note] Changing the Inquisitor
> The charter and rubric change only with your approval (Law 8). Changing the rubric bumps its version, so scores are only compared within one version.

---

## 9. What Claude will and won't change

| Will change | Won't change |
|---|---|
| Vale geology files and `Mapping/` | Anything belonging to `red-maw-dnd` |
| This project's state, board, decisions | Other projects |
| Prompts, handovers, log, inbox items | `CLAUDE.md`, templates, scripts |
| | Anything deleted, without asking |

---

## 10. Tips and troubleshooting

- **Claude seems to have forgotten something:** it only knows what's in the state file, plus your handover or prompt. Type `checkpoint` more often, or use `handover for:`.
- **A boot ran over budget:** Claude says so in one line. Mention it with `pilot note:` so it gets fixed.
- **Something annoys you:** type `pilot note: …`. It goes in the log for the 29 Nov review.
- **Big files:** in normal work, Claude never opens the large height maps. It reads their README files instead. The science audit is the one exception (section 8), and only once you've approved it.
