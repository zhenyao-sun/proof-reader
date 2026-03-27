# Proof-Reader: Sentence-by-Sentence Mathematical Proofreading

> **A LaTeX+Skim workflow for substantive mathematical proofreading with AI assessments.**

**Version:** 8.0 (Substantive Mathematical Assessment)

---

## What This Is

- ✅ **LaTeX integration** — AI writes `\footnote{\textbf{[AI]} ...}` assessments
- ✅ **Auto-cleanup** — Removes previous AI footnotes before inserting new ones
- ✅ **Auto-compile** — `pdflatex -synctex=1` on every change
- ✅ **Skim forward search** — Jumps to sentence + highlights location
- ✅ **Ephemeral footnotes** — Never committed to git
- ✅ **Beautiful math** — Math rendered perfectly in Skim
- ✅ **Substantive assessments** — AI asks mathematical questions, not just typo detection
- ✅ **Confidence disclosure** — AI uses ✅/⚠️/❓/❌ to show verification status

---

## What's New in v8.0

| v7.0 (Old) | v8.0 (New) |
|------------|------------|
| "Keep footnotes < 2 lines" | "As long as needed for substance (typical 2-5 lines)" |
| Shallow "No issues" responses | Mathematical questions at every sentence |
| Binary: Issue / No issues | Four levels: ✅/⚠️/❓/❌ |
| Template: Type + Description | Structure: Claim + Verification + Questions + Confidence |
| AI as typo detector | AI as mathematical reader |

**See:** `AGENTS.md` for full v8.0 specification.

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
2. AI assesses internally (Tier 1/2/3 evaluation with mathematical questions)
3. AI edits .tex file directly using edit tool:
   - Constructs substantive LaTeX footnote: \footnote{\textbf{[AI]} Claim... Verification... Questions... ✅/⚠️/❓/❌}
   - Inserts at correct sentence boundary
4. AI compiles using simple tool: ./tools/compile.sh paper.tex
5. AI triggers Skim using simple tool: ./tools/skim.sh <line> paper.pdf
6. Skim jumps to the sentence (correct page)
7. Skim highlights the sentence location
8. Footnote appears at bottom of page
9. User reads in Skim, responds in chat
10. Next sentence: AI removes footnote via direct edit, repeats
```

**Assessment Format (v8.0):**
```latex
The solution exists.\footnote{\textbf{[AI]} Claim: Existence via Banach fixed point. 
Verification: Contraction constant $L < 1$ shown in Lemma 3.2. 
Question: Does Lemma 3.2 apply to infinite-dimensional case? 
✅ Verified.}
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
├── README.md                    # This file (human documentation)
├── AGENTS.md                    # AI agent handbook (workflow specification, v8.0)
├── tools/
│   ├── compile.sh              # Simple pdflatex wrapper
│   └── skim.sh                 # Simple Skim forward search wrapper
├── guides/
│   ├── citation-verification.md    # How to verify references (updated v8.0)
│   ├── footnote-format.md          # Assessment writing (updated v8.0)
│   ├── mathematical-questions.md   # NEW: What questions to ask (v8.0)
│   ├── placement-examples.md       # Visual examples of correct/incorrect placement
│   └── tier-evaluation.md          # Tier 1/2/3 evaluation (updated v8.0)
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
| **1. Formal** | HIGHEST | Undefined terms, logical gaps, citation mismatches, **mathematical questions** |
| **2. Clarity** | MEDIUM | Ambiguous quantifiers, unclear phrasing |
| **3. Conventions** | LOWEST | Non-standard notation (only when confident) |

**New in v8.0:** Tier 1 now includes mathematical questions like "Does this claim follow?", "Are hypotheses satisfied?", "Is this approximation or exact?"

---

## Example Session (v8.0)

```
User: "Start proofreading paper.tex from Theorem 1"

AI: [Reads sentence using read_file tool]
    [Assesses: Claim + Verification + Mathematical Questions + Confidence]
    [Edits file directly using edit tool with full context]
    [Runs: ./tools/compile.sh paper.tex]
    [Runs: ./tools/skim.sh 41 paper.pdf]
    ✓ Footnote inserted at line 42
    ✓ Compilation completed
    ✓ Forward search to line 41

[Skim jumps to page 2, highlights sentence]
[Footnote at bottom: "[AI] Claim: CDI rate independent of Φ. Verification: 
Ordinary branching O(v), catalytic O(v²); near t=0, v² dominates. 
Question: Is this rigorous for infinite initial population? See Lemma 1.8. 
⚠️ Plausible, relies on Lemma 1.8."]

User: "agree"

AI: [Removes footnote via direct edit, moves to next sentence]
```

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| v8.0 | 2026-03-27 | Substantive assessments: Claim+Verification+Questions+Confidence; ✅/⚠️/❓/❌ levels; NEW mathematical-questions.md |
| v7.0 | 2026-03-26 | Restructured with Quick Reference Card |
| v6.0 | 2026-03-25 | Direct file editing (no Python wrapper) |
| v5.0 | 2026-03-25 | LaTeX+Skim workflow with Skim forward search + highlight |

---

## License

MIT License

---

## Contact

- **Repo**: github.com/zhenyaosun/proof-reader
