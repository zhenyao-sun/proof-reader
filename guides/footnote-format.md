# Footnote Format Guide

**Purpose:** How to write clear, substantive, readable assessment footnotes.

---

## ⚠️ WHY THIS MATTERS

From session 2026-03-26:
- AI wrote shallow "No issues" footnotes that added no value
- AI used markdown `**` in LaTeX (doesn't render)
- Footnotes were either too short (useless) or too long (unreadable)

**Goal:** Substantive mathematical assessments in 2-5 lines (longer if needed).

---

## 📏 LENGTH GUIDELINES

### Target: As Long as Needed for Substance

```
✅ GOOD (substantive, 3-4 lines):
\footnote{\textbf{[AI]} Citation: Claims \cite{MR4698025} Theorem 1.4(v) proves 
$L^1$ convergence. Verification: Opened PDF, found theorem on p.12: states 
$(\int_U v_t)^{-1} Y_t(U) \to 1$ in $L^1$. Match: Exact. Our $Z_t$ = their $Y_t$. 
✅ Verified.}

❌ BAD (shallow, 1 line):
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Theorem 1.4 verified. No issues.}

❌ BAD (too long, 8+ lines):
\footnote{\textbf{[AI]} I opened the PDF file MR4698025.pdf and searched for 
Theorem 1.4. After reading through several pages, I found it on page 12. 
The theorem states several equivalent conditions, and part (v) specifically 
addresses the L^1 convergence that the author claims. The notation is slightly 
different but the mathematical content is the same. I think this is correct.}
```

### Why Substance Matters

1. **User learning** — Footnotes should enhance mathematical understanding
2. **Trust building** — Specific verification builds confidence
3. **Error detection** — Shallow "No issues" misses mathematical problems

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

### Core Principle: Substance Over Brevity

**Every assessment must address:**
1. **CLAIM:** What mathematical claim does this sentence make?
2. **VERIFICATION:** What did I actually check? (specific, not generic)
3. **MATHEMATICAL QUESTIONS:** What concerns, gaps, or insights arise?
4. **CONFIDENCE:** ✅/⚠️/❓/❌

### Basic Structure

```
\footnote{\textbf{[AI]} <CLAIM>. <VERIFICATION>. <MATHEMATICAL QUESTIONS>. <CONFIDENCE>}
```

### Components

| Component | Purpose | Good Example | Bad Example |
|-----------|---------|--------------|-------------|
| **CLAIM** | Sentence's mathematical content | "CDI rate independent of $\Phi$" | "Claim" |
| **VERIFICATION** | Specific checks performed | "Opened MR4698025.pdf, Theorem 1.4(v) on p.12" | "Verified" |
| **QUESTIONS** | Mathematical concerns/insights | "Why is $\Phi$ absent from PDE?" | "No issues" |
| **CONFIDENCE** | Confidence level | ✅/⚠️/❓/❌ | (missing) |

---

## 📋 BY SENTENCE TYPE

### Definition

**Good (substantive):**
```latex
\footnote{\textbf{[AI]} Definition: CDI property with two conditions ($Z_t(U)<\infty$ 
for $t>0$, explosion as $t\downarrow 0$ in probability). 
Verification: Matches Definition 1.2 in \cite{MR4698025}. 
Question: "In probability" vs $L^1$ convergence in Theorem 1.6—check compatibility. 
✅ Verified.}
```

**Bad (shallow):**
```latex
\footnote{\textbf{[AI]} Definition: CDI property. Two conditions. No issues.}
```

---

### Citation

**Good (substantive):**
```latex
\footnote{\textbf{[AI]} Citation: Claims \cite{MR4698025} Theorem 1.4(v) proves $L^1$ 
convergence. Verification: Opened PDF, theorem on p.12 states 
$(\int_U v_t)^{-1} Y_t(U) \to 1$ in $L^1$. Match: Exact. Note: Their $Y_t$ = our $Z_t$. 
✅ Verified.}
```

**Bad (shallow):**
```latex
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Theorem 1.4 verified. Accurate. No issues.}
```

---

### Notation

**Good (substantive):**
```latex
\footnote{\textbf{[AI]} Notation: $\bar A$ denotes closure of set $A$. 
Verification: Consistent with usage in Section 1.1, Definition 1.1. 
Standard notation in topology. No conflict with other uses in paper. 
✅ Verified.}
```

**Bad (shallow):**
```latex
\footnote{\textbf{[AI]} Notation: $\bar A$ denotes closure. Standard. No issues.}
```

---

### Claim/Result

**Good (substantive):**
```latex
\footnote{\textbf{[AI]} Claim: CDI rate depends on $\Psi'(0+)$ (mean-field effect) 
but not on $\Phi$ (ordinary branching). 
Verification: Ordinary branching is $O(v)$, catalytic is $O(v^2)$; near $t=0$, 
$v\to\infty$, so $v^2$ dominates. 
Question: Is this approximation rigorous for infinite initial population? 
See Lemma 1.8 for proof. ⚠️ Plausible, relies on Lemma 1.8.}
```

**Bad (shallow):**
```latex
\footnote{\textbf{[AI]} Claim: CDI rate independence. Standard result. No issues.}
```

---

### Transition

**Good (substantive):**
```latex
\footnote{\textbf{[AI]} Transition: Introduces PDE \eqref{PDE} to characterize CDI rate. 
Verification: Equation matches \cite{MR1429263} (4.1) but $\Phi$ term omitted. 
Question: Why no $\Phi(v)$ term? Ordinary branching should contribute. 
Check if this is approximation or exact. ❓ Needs clarification.}
```

**Bad (shallow):**
```latex
\footnote{\textbf{[AI]} Transition: Sets up PDE. No issues.}
```

---

### Remark

**Good (substantive):**
```latex
\footnote{\textbf{[AI]} Remark: LCBM is SBBM special case ($\beta_0=0$, $q_1=1$). 
Verification: With these parameters, $\Phi\equiv 0$, $\Psi(z) = \beta_c z^2$ 
(pure catalytic, no branching). Matches LCBM definition in \cite{MR4698025}. 
Accurate characterization. ✅ Verified.}
```

**Bad (shallow):**
```latex
\footnote{\textbf{[AI]} Remark: LCBM as SBBM special case. Consistent. No issues.}
```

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
