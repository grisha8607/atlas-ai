# Atlas AI

Atlas helps you find tasks, deadlines and risks in Markdown project notes. Each answer includes file names and line numbers so you can check the evidence.

## Example · Release readiness

**Question** — What could delay the Windows audio check?

**Illustrative answer** — The team is waiting for a test device. That could delay the Windows audio check, which is due January 8, 2027.

| Source | Original note |
| --- | --- |
| [release.md, line 2](notes/release.md#L2) | `- [ ] Check Windows audio by 2027-01-08` |
| [release.md, line 3](notes/release.md#L3) | `- Risk: waiting for a test device` |

The notes confirm the deadline and the wait for hardware. The possible delay is an inference. The sample answer above was written to illustrate how to interpret the evidence.

## Try it with the included notes

From the repository root, run this command with Python 3.11.

```bash
python atlas.py notes "What could delay the Windows audio check?" --offline
```

Offline mode uses fixed task, date and risk filters for any question. It prints the matching lines directly.

```text
Offline evidence review

release.md:2  - [ ] Check Windows audio by 2027-01-08
release.md:3  - Risk: waiting for a test device
```

## Generate an answer with a local model

Start Ollama and run the following commands.

```bash
ollama pull qwen2.5:3b
python atlas.py notes "What could delay the Windows audio check?"
```

Qwen chooses tools and search terms based on the question and the previous goal for this folder. Atlas collects matching lines, then asks Qwen to summarize them. It checks citation IDs against the collected evidence. A valid ID alone cannot establish that the summary is accurate.

## Tests and data handling

Run `python -m unittest` for offline tests.

Atlas stores goals, plans and reports with cited excerpts locally in `atlas.sqlite`. Use only notes you are authorized to process. The planner cannot run shell commands or edit notes. The scan covers up to 50 top-level Markdown files of at most 200,000 bytes each and uses up to 240 characters per line.
