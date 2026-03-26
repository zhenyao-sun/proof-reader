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

## How It Works

```
1. AI reads sentence from .tex file
2. AI assesses internally (Tier 1/2/3 evaluation)
3. AI runs: python3 tools/latex_assistant.py insert <file> <line> "<text>"
   a. Removes old \footnote{\textbf{[AI]}...} (regex cleanup)
   b. Inserts new: Sentence.\footnote{\textbf{[AI]} Assessment...}
   c. Runs: pdflatex -synctex=1
   d. Runs: Skim displayline -r <line> (forward search + highlight)
4. Skim jumps to the sentence (correct page)
5. Skim highlights the sentence location
6. Footnote appears at bottom of page
7. User reads in Skim, responds in chat
8. Next sentence: AI removes footnote, repeats
```

**Assessment Format:**
```latex
The solution exists.\footnote{\textbf{[AI]} Well-formulated. 
Banach fixed point applies since $L < 1$.}
```

---

## Tool Commands

```bash
# Insert assessment (auto-cleanup + compile + forward search)
python3 tools/latex_assistant.py insert paper.tex 42 "Assessment with $math$"

# The script handles everything:
# 1. Regex cleanup of old \footnote{\textbf{[AI]}...}
# 2. Insert new footnote at line 42
# 3. pdflatex -synctex=1
# 4. Skim displayline -r 41 (forward search to sentence)
```

---

## Repository Structure

```
proof-reader/
├── README.md                    # Human documentation
├── AGENTS.md                    # AI agent handbook (workflow specification)
├── tools/
│   └── latex_assistant.py       # Helper script (insert/compile/forward-search)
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

## Example Session

```
User: "Start proofreading paper.tex from Section 3.2"

AI: [Reads sentence from line 42]
    [Runs: python3 tools/latex_assistant.py insert ...]
    ✓ Inserted assessment after line 42
    ✓ Compilation completed
    ✓ Forward search to line 41

[Skim jumps to page 2, highlights sentence]
[Footnote at bottom: "[AI] Well-formulated. $X_t$ defined in Section 3.1."]

User: "agree"

AI: [Removes footnote, moves to next sentence]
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
