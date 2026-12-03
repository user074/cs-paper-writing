# cs-paper-writing

The more I use AI to write my papers, the more I realize how trash its writing is. It is a non-human way of writing since LLMs take in a whole context at once and post training probably worsens that habit. People read one sentence after another, and good writing is built for humans. Anyway this is yet another attempt to make an AI write like a human.

It targets computer science conference papers and builds on *The Elements of Style*, which I appreciate for teaching me basic writing. The design is to let the agent learn to write human sentences, then CS paragraphs, then a coherent paper.

## Install

Paste this into your coding agent (Claude Code, Codex, Gemini CLI, Antigravity, Cursor, or another):

```text
Install the agent skill from https://github.com/user074/cs-paper-writing so that you (the coding agent I am talking to right now) can use it.

1. Shallow-clone the repo into a temporary directory.
2. The skill is the folder skills/cs-paper-writing/ (it holds SKILL.md, references/, assets/, scripts/). Install exactly that folder, not the whole repo, and keep the folder name cs-paper-writing.
3. Copy it into the user-level skills directory that YOU load skills from. Known locations:
   - Claude Code: ~/.claude/skills/
   - Codex CLI: $CODEX_HOME/skills/ (default ~/.codex/skills/)
   - Gemini CLI: ~/.gemini/skills/
   - Any other agent: use your own documentation to find where you load SKILL.md skills from.
   If a cs-paper-writing folder already exists there, replace it.
4. If you do not support SKILL.md skills, copy the folder to ~/.agent-skills/cs-paper-writing/ instead and add one line to your persistent instructions file (e.g. AGENTS.md or GEMINI.md): "For any paper-writing task, read and follow ~/.agent-skills/cs-paper-writing/SKILL.md."
5. Only copy files. Do not run any script from the repo during installation.
6. Verify that <skills-dir>/cs-paper-writing/SKILL.md exists and show me its name and description lines.
7. Delete the temporary clone, then tell me the install path and whether I need to restart the session.
```

To update, paste it again.

## Use

Ask in plain words:

```text
Use the cs-paper-writing skill to tighten my introduction in intro.tex.
```

The agent names the rule behind each edit, such as *Omit needless words: cut "it is worth noting that"*.

## More

<details>
<summary>What the skill does</summary>

It has three layers:

1. **Soul: *The Elements of Style*.** This layer governs every sentence: omit needless words, use the active voice, put statements in positive form, use concrete language, and do not overstate (`references/elements-of-style.md`).
2. **Skeleton: CS writing basics.** Templates, sentence skeletons, and annotated examples for the Abstract, Introduction, Method, Experiments, and reviewer self-audit, adapted from [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills).
3. **Toolbox.** Guides to paragraph flow, figures, theory, systems papers, submission checks, and rebuttals, plus a LaTeX linter.

The agent loads only the files a task needs.

</details>

<details>
<summary>The linter</summary>

`scripts/paper_lint.py` needs only Python 3.8+. Each finding names the rule it breaks:

```bash
python3 ~/.claude/skills/cs-paper-writing/scripts/paper_lint.py main.tex
```

```
main.tex:5: warning [throat-clearing] Delete; state the claim directly. (Omit needless words)  "It is worth noting that"
main.tex:8: error [anonymity] Self-citation in the first person breaks double-blind review; ...
```

Options: `--min-severity warning`, `--camera-ready` (skips anonymity checks), `--format json`, `--strict` (exits 1 on warnings).

</details>

<details>
<summary>Contributing</summary>

```bash
python3 -m unittest discover tests -v
```

</details>

## Credits

- **William Strunk Jr., *The Elements of Style* (1918)**, which is in the public domain. Rule names from E. B. White's later editions are paraphrased.
- **[Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)** (MIT), which organizes Prof. Peng Sida's [research-writing notes](https://github.com/pengsida/learning_research). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- **Gopen and Swan, *The Science of Scientific Writing* (1990).**

[MIT License](LICENSE) © 2026 Jianing Qi
