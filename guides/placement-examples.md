# Footnote Placement Examples

**Purpose:** Visual examples of correct and incorrect footnote placement.

---

## ⚠️ WHY THIS MATTERS

From session 2026-03-26:
- AI placed footnotes mid-sentence
- AI placed footnotes on separate lines instead of inline
- Footnotes appeared in wrong locations in PDF

**Rule:** Footnotes go at the END of the complete sentence, inline.

---

## 📍 GOLDEN RULE

```
A footnote attaches to a SENTENCE, not a word, line, or paragraph.
Place it AFTER the sentence's terminal punctuation (., ?, !).
```

---

## ✅ CORRECT PLACEMENTS

### Simple Sentence

```latex
The solution exists.\footnote{\textbf{[AI]} Claim: Existence proved in \cite{X}. No issues.}
```

**Visual:**
```
The solution exists.¹

───────────────────────────────────────
¹ [AI] Claim: Existence proved in [X]. No issues.
```

---

### Sentence with Inline Math

```latex
For every $x \in \mathbb R$, we have $f(x) > 0$.\footnote{\textbf{[AI]} Claim: Positivity holds. No issues.}
```

**Visual:**
```
For every x ∈ ℝ, we have f(x) > 0.¹

───────────────────────────────────────
¹ [AI] Claim: Positivity holds. No issues.
```

---

### Sentence with Itemize/Enumerate

```latex
We have the following conditions:
\begin{itemize}
    \item[(i)] $Z_t(U) < \infty$ for all $t > 0$,
    \item[(ii)] $\lim_{t\downarrow 0} Z_t(U) = \infty$.
\end{itemize}\footnote{\textbf{[AI]} Definition: CDI property has two conditions. Clear. No issues.}
```

**Visual:**
```
We have the following conditions:
  (i) Z_t(U) < ∞ for all t > 0,
  (ii) lim_{t↓0} Z_t(U) = ∞.¹

───────────────────────────────────────
¹ [AI] Definition: CDI property has two conditions. Clear. No issues.
```

---

### Sentence with Displayed Equation

```latex
The function is defined by
\begin{equation}
    \Phi(z) = \beta_0 \sum_{k=0}^\infty p_k (1-z)^k.
\end{equation}\footnote{\textbf{[AI]} Definition: Ordinary branching mechanism. Standard. No issues.}
```

**Visual:**
```
The function is defined by
    Φ(z) = β₀ Σ pₖ(1-z)ᵏ .¹

───────────────────────────────────────
¹ [AI] Definition: Ordinary branching mechanism. Standard. No issues.
```

---

### Parenthetical Remark

```latex
(Note that LCBM is a particular SBBM with parameters $\beta_0 = 0$ and $q_1 = 1$.)\footnote{\textbf{[AI]} Remark: LCBM as SBBM special case. Consistent. No issues.}
```

**Visual:**
```
(Note that LCBM is a particular SBBM with parameters β₀=0 and q₁=1.)¹

───────────────────────────────────────
¹ [AI] Remark: LCBM as SBBM special case. Consistent. No issues.
```

---

### Sentence with Citation

```latex
This was proved in \cite{MR4698025}*{Theorem 1.4}.\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Theorem 1.4 verified. Accurate. No issues.}
```

**Visual:**
```
This was proved in [BMS24, Theorem 1.4].¹

───────────────────────────────────────
¹ [AI] Citation: [BMS24] Theorem 1.4 verified. Accurate. No issues.
```

---

## ❌ INCORRECT PLACEMENTS

### Mid-Sentence (WRONG)

```latex
❌ WRONG:
Then, for any $x$,\footnote{\textbf{[AI]} ...} we have $f(x) > 0$.

✅ RIGHT:
Then, for any $x$, we have $f(x) > 0$.\footnote{\textbf{[AI]} ...}
```

**Why wrong:** Footnote breaks the sentence flow.

---

### Before Itemize (WRONG)

```latex
❌ WRONG:
We have:\footnote{\textbf{[AI]} ...}
\begin{itemize}
    \item First condition,
    \item Second condition.
\end{itemize}

✅ RIGHT:
We have:
\begin{itemize}
    \item First condition,
    \item Second condition.
\end{itemize}\footnote{\textbf{[AI]} ...}
```

**Why wrong:** Footnote should attach to complete statement, not introduction.

---

### After Each Item (WRONG)

```latex
❌ WRONG:
\begin{itemize}
    \item First.\footnote{\textbf{[AI]} ...}
    \item Second.\footnote{\textbf{[AI]} ...}
\end{itemize}

✅ RIGHT:
\begin{itemize}
    \item First,
    \item Second.
\end{itemize}\footnote{\textbf{[AI]} ...}
```

**Why wrong:** One footnote per sentence, not per item.

---

### On Separate Line (WRONG)

```latex
❌ WRONG:
The solution exists.
\footnote{\textbf{[AI]} ...}

✅ RIGHT:
The solution exists.\footnote{\textbf{[AI]} ...}
```

**Why wrong:** Footnote should be inline, attached to the sentence.

---

### After Paragraph (WRONG)

```latex
❌ WRONG:
First sentence. Second sentence. Third sentence.
\footnote{\textbf{[AI]} ...}

✅ RIGHT:
First sentence.\footnote{\textbf{[AI]} ...} Second sentence. Third sentence.
```

**Why wrong:** Each sentence gets its own footnote at its end.

---

## 🔍 SPECIAL CASES

### Sentence Ending with Abbreviation

```latex
❌ AMBIGUOUS:
The result holds for i.e.\footnote{\textbf{[AI]} ...}

✅ CLEAR:
The result holds for the specified cases.\footnote{\textbf{[AI]} ...}
```

**Tip:** Avoid abbreviations that end with `.` before footnotes.

---

### Multiple Citations

```latex
✅ RIGHT:
This was studied in \cite{A, B, C}.\footnote{\textbf{[AI]} Citations: All three references support claim. Verified. No issues.}
```

**Tip:** One footnote for the sentence, even with multiple citations.

---

### Equation with Tag

```latex
✅ RIGHT:
\begin{equation}
    \Phi(z) = \beta_0 \sum_{k=0}^\infty p_k (1-z)^k. \label{eq:Phi}
\end{equation}\footnote{\textbf{[AI]} Definition: Ordinary branching mechanism. Standard. No issues.}
```

**Tip:** Footnote after `\end{equation}`, not after `\label`.

---

## 📊 PLACEMENT DECISION TREE

```
Is the sentence complete?
│
├─ NO → Keep reading
│
└─ YES → Does it end with ., ?, or!?
         │
         ├─ NO → Keep reading (might be multi-part sentence)
         │
         └─ YES → Place footnote HERE
                  ↓
           Sentence.\footnote{...}
```

---

## ✅ PLACEMENT CHECKLIST

Before inserting each footnote:

```
[ ] Sentence is complete (subject + verb + complete thought)?
[ ] Footnote is after terminal punctuation (., ?, !)?
[ ] Footnote is inline (not on separate line)?
[ ] No text between sentence end and footnote?
[ ] For itemize/equation: footnote after \end{...}?
```

---

## 📚 RELATED GUIDES

- `footnote-format.md` — How to write assessments
- `citation-verification.md` — How to verify references
- `tier-evaluation.md` — What to check in assessments
- `../AGENTS.md` — Main workflow

---

**Version:** 1.0 (2026-03-26)  
**Created:** Session reflection on footnote placement errors
