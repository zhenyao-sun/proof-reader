# Footnote Format Guide

**Purpose:** How to write clear, concise, readable assessment footnotes.

---

## ⚠️ WHY THIS MATTERS

From session 2026-03-26:
- AI wrote dense paragraph footnotes (5+ lines)
- Used markdown `**` in LaTeX (doesn't render)
- Footnotes looked visually bad in PDF

**Goal:** Keep footnotes under 2 lines, LaTeX-compatible, readable.

---

## 📏 LENGTH GUIDELINES

### Target: Under 2 Lines

```
✅ GOOD (1-2 lines):
\footnote{\textbf{[AI]} Definition: Standard bounded set definition. Clear. No issues.}

❌ BAD (5+ lines):
\footnote{\textbf{[AI]} This sentence defines the bounded set concept which is 
important for understanding the theorem. The definition uses standard notation 
and is consistent with earlier definitions. I verified that all objects are 
properly defined and the mathematical content is accurate. No issues.}
```

### Why Short Matters

1. **PDF readability** — Long footnotes crowd the page bottom
2. **User experience** — Quick to read, easy to scan
3. **AI discipline** — Forces you to identify the KEY point only

---

## 🚫 NO MARKDOWN IN LATEX

### Forbidden Characters

| Character | Markdown Meaning | LaTeX Problem |
|-----------|------------------|---------------|
| `**` | Bold | Renders as literal `**` |
| `__` | Underline | Renders as literal `__` |
| `#` | Header | Renders as literal `#` |
| `[]` | Link | May conflict with LaTeX syntax |

### Wrong vs Right

```latex
❌ WRONG (markdown):
\footnote{\textbf{[AI]} **Citation**: \cite{MR4698025} **verified**. No issues.}

✅ RIGHT (LaTeX only):
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} verified. No issues.}
```

```latex
❌ WRONG (markdown headers):
\footnote{\textbf{[AI]} # Structure: Definition. # Verification: OK.}

✅ RIGHT (plain text):
\footnote{\textbf{[AI]} Structure: Definition. Verification: OK. No issues.}
```

---

## 📝 ASSESSMENT TEMPLATE

### Basic Structure

```
\footnote{\textbf{[AI]} <TYPE>: <DESCRIPTION>. <VERIFICATION>. <ISSUE>.}
```

### Components

| Component | Purpose | Example |
|-----------|---------|---------|
| **TYPE** | Sentence function | Definition, Citation, Notation, Claim, Transition, Remark |
| **DESCRIPTION** | 1-phrase summary | "Standard bounded set", "Theorem 1.4 verified" |
| **VERIFICATION** | What you checked | "All objects defined", "Reference matches" |
| **ISSUE** | Problems or none | "No issues", "Undefined term: X" |

---

## 📋 BY SENTENCE TYPE

### Definition

```latex
\footnote{\textbf{[AI]} Definition: CDI property formal definition. Two conditions. No issues.}
```

### Citation

```latex
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Theorem 1.4 verified. Accurate. No issues.}
```

### Notation

```latex
\footnote{\textbf{[AI]} Notation: $\bar A$ denotes closure. Standard. No issues.}
```

### Claim/Result

```latex
\footnote{\textbf{[AI]} Result: Characterizes explosion condition. Matches \cite{MR4698025}. No issues.}
```

### Transition

```latex
\footnote{\textbf{[AI]} Transition: Announces generalization to SBBM. Sets up Theorem 1.6. No issues.}
```

### Remark

```latex
\footnote{\textbf{[AI]} Remark: LCBM as SBBM special case ($\beta_0=0, q_1=1$). Consistent. No issues.}
```

---

## 🎨 FORMATTING TIPS

### Use LaTeX Math for Symbols

```latex
✅ RIGHT:
\footnote{\textbf{[AI]} Notation: $\bar A$ denotes closure. Standard. No issues.}

❌ WRONG:
\footnote{\textbf{[AI]} Notation: bar A denotes closure. Standard. No issues.}
```

### Abbreviate When Clear

```latex
✅ GOOD:
\footnote{\textbf{[AI]} Citation: \cite{MR2162813} circle T verified. Accurate.}

❌ TOO LONG:
\footnote{\textbf{[AI]} Citation: The reference \cite{MR2162813} by Hobson and 
Tribe studies the process on the circle T which matches the claim.}
```

### Omit Obvious Words

```latex
✅ CONCISE:
\footnote{\textbf{[AI]} Definition: Standard. Clear. No issues.}

❌ REDUNDANT:
\footnote{\textbf{[AI]} This is a definition which is standard and clear. There are no issues.}
```

---

## 🔍 BEFORE/AFTER EXAMPLES

### Example 1: Citation Assessment

**Before (too long, markdown):**
```latex
\footnote{\textbf{[AI]} **Citation Verification**: I checked the paper 
\cite{MR4698025} and read Theorem 1.4 carefully. The theorem states that 
the population is finite if and only if the intersection is bounded, which 
matches exactly what the sentence claims. So this is accurate. No issues.}
```

**After (concise, no markdown):**
```latex
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Theorem 1.4 verified. Accurate. No issues.}
```

---

### Example 2: Definition Assessment

**Before (paragraph):**
```latex
\footnote{\textbf{[AI]} This sentence provides the formal definition of the 
coming down from infinity property. It has two conditions: first that Z_t(U) 
is finite for all positive times, and second that the limit as t goes to zero 
is infinity in probability. Both conditions are clearly stated. No issues.}
```

**After (concise):**
```latex
\footnote{\textbf{[AI]} Definition: CDI property formal definition. Two conditions. Clear. No issues.}
```

---

### Example 3: Notation Assessment

**Before (markdown, verbose):**
```latex
\footnote{\textbf{[AI]} **Notation**: The symbol $\bar A$ is **standard notation** 
for the closure of a set A. This is used throughout the paper consistently. 
No issues here.}
```

**After (clean):**
```latex
\footnote{\textbf{[AI]} Notation: $\bar A$ denotes closure. Standard. No issues.}
```

---

## ✅ QUALITY CHECKLIST

Before finalizing each footnote:

```
[ ] Under 2 lines when rendered in PDF?
[ ] No markdown (**, __, #)?
[ ] Math uses $...$?
[ ] Type identified (Definition, Citation, etc.)?
[ ] Verification mentioned?
[ ] Issue status clear (No issues / Specific problem)?
[ ] Concise (no redundant words)?
```

---

## 🚨 COMMON MISTAKES

| Mistake | Example | Fix |
|---------|---------|-----|
| **Markdown bold** | `**verified**` | Remove `**` |
| **Paragraph mode** | 5-line explanation | Cut to 1-2 lines |
| **Redundant words** | "This sentence provides..." | Start with type |
| **Missing type** | No category label | Add: Definition, Citation, etc. |
| **No verification** | "No issues" only | Add what you checked |

---

## 📚 RELATED GUIDES

- `citation-verification.md` — How to verify references
- `placement-examples.md` — Where to place footnotes
- `tier-evaluation.md` — What to check in assessments
- `../AGENTS.md` — Main workflow

---

**Version:** 1.0 (2026-03-26)  
**Created:** Session reflection on footnote format issues
