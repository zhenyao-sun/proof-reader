# Proof-Read-a-Sentence

> **A LaTeX+Skim workflow for sentence-by-sentence mathematical proofreading with AI assessments.**

---

## What This Is

- ✅ **LaTeX integration** — AI writes `\footnote{\textbf{[AI]} ...}` assessments
- ✅ **Auto-cleanup** — Removes previous AI footnotes before inserting new ones
- ✅ **Auto-compile** — `pdflatex -synctex=1` on every change
- ✅ **Skim forward search** — Jumps to sentence + highlights location
- ✅ **Ephemeral footnotes** — Never committed to git
- ✅ **Beautiful math** — Math rendered perfectly in Skim

---

## Quick Start

**Prerequisites:**
- macOS with LaTeX (MacTeX/texlive)
- Skim PDF viewer: `brew install --cask skim`
- Python 3

**Workflow:**
1. **Copy** `AGENTS.md` content
2. **Paste** into your LLM chat
3. **Specify** LaTeX file: "Start proofreading paper.tex from Section 3.2"
4. **Read in Skim** — AI writes footnotes, compiles, forward searches
5. **Respond in chat** — "agree" → next, "actually..." → re-assess

---

## How It Works (Prompt-Centric Design)

```
1. AI reads sentence from .tex file using read_file tool
2. AI assesses internally (Tier 1/2/3 evaluation)
3. AI edits .tex file directly using edit tool:
   - Constructs proper LaTeX footnote: \footnote{\textbf{[AI]} Assessment...}
   - Inserts at correct sentence boundary
4. AI compiles using simple tool: ./tools/compile.sh paper.tex
5. AI triggers Skim using simple tool: ./tools/skim.sh <line> paper.pdf
6. Skim jumps to the sentence (correct page)
7. Skim highlights the sentence location  
8. Footnote appears at bottom of page
9. User reads in Skim, responds in chat
10. Next sentence: AI removes footnote via direct edit, repeats
```

**Assessment Format:**
```latex
The solution exists.\footnote{\textbf{[AI]} Well-formulated.
Banach fixed point applies since $L < 1$.}
```

---

## Tool Commands (Minimal & Simple)

```bash
# Compile LaTeX (simple wrapper)
./tools/compile.sh paper.tex

# Skim forward search (simple wrapper)  
./tools/skim.sh 42 paper.pdf
```

**Key Principle**: AI handles all complex logic (assessment, placement, editing) directly. Tools only handle simple repetitive tasks (compilation, Skim commands).

---

## Repository Structure

```
proof-reader/
├── README.md                    # Human documentation
├── AGENTS.md                    # AI agent handbook (workflow specification)
├── tools/
│   ├── compile.sh              # Simple pdflatex wrapper
│   └── skim.sh                 # Simple Skim forward search wrapper
└── test/
    └── sample.tex               # Test file
```

---

## Git Strategy

| Content | Commit? |
|---------|---------|
| AI assessment footnotes | ❌ **NEVER** — ephemeral |
| Actual text improvements | ✅ **YES** — user confirmed |

The `.gitignore` excludes LaTeX build artifacts (`.aux`, `.log`, `.synctex.gz`, etc.).

---

## Tier System

| Tier | Priority | Checks |
|------|----------|--------|
| **1. Formal** | Highest | Undefined terms, logical gaps, circular reasoning |
| **2. Clarity** | Medium | Ambiguous quantifiers, unclear phrasing |
| **3. Conventions** | Lowest | Non-standard notation (only when confident) |

---

## Example Session (Prompt-Centric)

```
User: "Start proofreading paper.tex from Section 3.2"

AI: [Reads sentence using read_file tool]
    [Assesses internally using Tier evaluation]
    [Edits file directly using edit tool with full context]
    [Runs: ./tools/compile.sh paper.tex]
    [Runs: ./tools/skim.sh 41 paper.pdf]
    ✓ Footnote inserted at line 42
    ✓ Compilation completed  
    ✓ Forward search to line 41

[Skim jumps to page 2, highlights sentence]
[Footnote at bottom: "[AI] Well-formulated. $X_t$ defined in Section 3.1."]

User: "agree"

AI: [Removes footnote via direct edit, moves to next sentence]
```

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| v5.0 | 2026-03-25 | LaTeX+Skim workflow with Skim forward search + highlight |

---

## License

MIT License

---

## Contact

- **Repo**: github.com/zhenyaosun/proof-reader
