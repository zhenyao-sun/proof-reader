# Tier Evaluation Guide

**Purpose:** Detailed guidance on Tier 1, 2, and 3 evaluation during proofreading.

---

## 🎯 TIER OVERVIEW

| Tier | Priority | When to Check | What to Flag |
|------|----------|---------------|--------------|
| **Tier 1** | HIGHEST | ALWAYS | Undefined terms, logical gaps, citation mismatches |
| **Tier 2** | MEDIUM | When Tier 1 passes | Ambiguous pronouns, convoluted phrasing |
| **Tier 3** | LOWEST | Only when VERY confident | Non-standard notation, style deviations |

---

## 🔍 TIER 1: FORMAL CORRECTNESS

**ALWAYS CHECK. ALWAYS FLAG ISSUES. EXPRESS CONFIDENCE USING ✅/⚠️/❓/❌.**

### What to Check

#### 1. Undefined Terminology

**Question:** Is every mathematical object defined before use?

**Example Issue:**
```latex
Sentence: "The intersection local time $L_t$ satisfies..."

Problem: "Intersection local time" used but never defined.

Footnote:
\footnote{\textbf{[AI]} Tier 1 Issue: "Intersection local time" undefined. 
Add definition or cite reference (e.g., Rosen 1987). ❌ Issue found.}
```

**How to Fix:**
- Add definition before first use
- Or cite a reference that defines it

---

#### 2. Citation Integrity

**Question:** Does the cited reference actually support the claim?

**Workflow:** See `citation-verification.md`

**Example:**
```latex
Sentence: "According to \cite{MR4698025}*{Theorem 1.4}, Z_t(U) is finite..."

You:
1. Open MR4698025.pdf
2. Read Theorem 1.4
3. Verify claim matches
4. Quote the exact statement from the source

Footnote (if verified):
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Theorem 1.4 verified. 
Their statement: "Y_t(U) < ∞ iff U ∩ supp(Λ,μ) bounded". 
Our Z_t = their Y_t (notation). ✅ Verified.}

Footnote (if mismatch):
\footnote{\textbf{[AI]} Tier 1 Issue: \cite{MR4698025} Theorem 1.4 states X, not Y. 
Claim incorrect. ❌ Issue found.}
```

---

#### 3. Logical Gaps

**Question:** Does "therefore", "thus", "hence" follow from previous statements?

**Example Issue:**
```latex
Sentence: "X is bounded. Therefore, Y converges."

Problem: No connection shown between X bounded and Y converging.

Footnote:
\footnote{\textbf{[AI]} Tier 1 Issue: Logical gap. "Therefore" not justified. 
Add: "Since X bounded implies Y bounded, and bounded martingales converge..." 
❌ Issue found.}
```

---

#### 4. Circular Reasoning

**Question:** Does claim A depend on B, and B depend on A?

**Example Issue:**
```latex
Lemma 3.1: "X holds by Theorem 2.5"
Theorem 2.5: "Y holds by Lemma 3.1"

Footnote:
\footnote{\textbf{[AI]} Tier 1 Issue: Circular reasoning. Lemma 3.1 uses Theorem 2.5 
which uses Lemma 3.1. Break cycle. ❌ Issue found.}
```

---

#### 5. Quantifier Scope Violations

**Question:** Are variables used outside their scope?

**Example Issue:**
```latex
Sentence: "For every $x \in \mathbb R$, we have $f(x) > 0$. Thus, $f(x) > 0$ for all $x$."

Problem: Second "x" might be ambiguous (which x?)

Footnote:
\footnote{\textbf{[AI]} Tier 1 Issue: Quantifier scope unclear. 
Revise: "Thus, f is positive." ❌ Issue found.}
```

---

#### 6. Mathematical Questions (NEW - CRITICAL)

**Ask these questions for EVERY sentence:**

| Question | Why It Matters | Example |
|----------|----------------|---------|
| "Does this claim follow from previous statements?" | Detects logical gaps | "X bounded. Therefore Y converges." → What theorem? |
| "Are the hypotheses of cited theorems satisfied?" | Prevents misapplication | Citing Theorem requiring finite measure to infinite measure case |
| "Is the notation consistent with definitions?" | Catches subtle errors | $W_t$ vs $B_t$ for Brownian motion |
| "Does this equation have all necessary terms?" | Detects missing physics | PDE without reaction term |
| "Is this an approximation or exact?" | Clarifies claim strength | Mean-field vs rigorous result |

**Example:**
```latex
Sentence: "The CDI rate is independent of $\Phi$ (ordinary branching)."

Footnote:
\footnote{\textbf{[AI]} Tier 1 Mathematical Question: Why independent of $\Phi$? 
Mechanism: Near $t=0$, $v\to\infty$, so $\Psi(v) \sim v^2$ dominates $\Phi(v) \sim v$. 
But is this rigorous for infinite initial population? 
Check Lemma 1.8 for proof. ⚠️ Plausible but relies on unverified lemma.}
```

#### 5. Quantifier Scope Violations

**Question:** Are variables used outside their scope?

**Example Issue:**
```latex
Sentence: "For every $x \in \mathbb R$, we have $f(x) > 0$. Thus, $f(x) > 0$ for all $x$."

Problem: Second "x" might be ambiguous (which x?)

Footnote:
\footnote{\textbf{[AI]} Tier 1 Issue: Quantifier scope unclear. Revise: "Thus, f is positive."}
```

---

### Tier 1 Assessment Template

```latex
\footnote{\textbf{[AI]} Tier 1 Issue (<Confidence>): <Problem>. <Fix>.}
```

**Examples:**
```latex
\footnote{\textbf{[AI]} Tier 1 Issue (High): "Intersection local time" undefined. Add definition.}
\footnote{\textbf{[AI]} Tier 1 Issue (High): \cite{X} Theorem 1.4 mismatch. Claim incorrect.}
\footnote{\textbf{[AI]} Tier 1 Issue (Medium): Logical gap. "Therefore" not justified. Add lemma ref.}
```

---

## ⚠️ TIER 2: STYLISTIC CLARITY

**CHECK WHEN TIER 1 PASSES. FLAG WHEN REASONABLY CONFIDENT.**

### What to Check

#### 1. Ambiguous Quantifiers

**Example:**
```latex
Sentence: "For all $x$, $f(x) > 0$. Therefore, $x > 0$."

Problem: Which $x$? The quantifier scope is unclear.

Footnote:
\footnote{\textbf{[AI]} Tier 2 Issue: "x" ambiguous. Suggest: "Therefore, any such x is positive."}
```

---

#### 2. Unclear Pronoun References

**Example:**
```latex
Sentence: "The process converges. This implies the result."

Problem: What is "this"? The convergence? The process?

Footnote:
\footnote{\textbf{[AI]} Tier 2 Issue: "This" ambiguous. Suggest: "The convergence implies the result."}
```

---

#### 3. Convoluted Phrasing

**Example:**
```latex
Sentence: "The, it being the case that X is bounded, we have, by the theorem, Y."

Problem: Hard to parse.

Footnote:
\footnote{\textbf{[AI]} Tier 2 Issue: Convoluted. Suggest: "Since X is bounded, the theorem gives Y."}
```

---

#### 4. Missing Connectives

**Example:**
```latex
Sentence: "X is bounded. Y converges."

Problem: Logical flow unclear. Add "therefore", "however", etc.

Footnote:
\footnote{\textbf{[AI]} Tier 2 Issue: Missing connective. Suggest: "X is bounded. Therefore, Y converges."}
```

---

### Tier 2 Assessment Template

```latex
\footnote{\textbf{[AI]} Tier 2 Issue (<Confidence>): <Problem>. Suggest: <Fix>.}
```

**Examples:**
```latex
\footnote{\textbf{[AI]} Tier 2 Issue (Medium): "This" ambiguous. Suggest: "The convergence implies..."}
\footnote{\textbf{[AI]} Tier 2 Issue (Low): Convoluted. Suggest: "Since X, the theorem gives Y."}
```

---

## 💡 TIER 3: DOMAIN CONVENTIONS

**ONLY FLAG WHEN VERY CONFIDENT. PRESENT AS SUGGESTIONS.**

### What to Check

#### 1. Non-Standard Notation

**Example:**
```latex
Sentence: "Let $\mathcal{G}_t$ be the filtration."

Issue: $\mathcal{F}_t$ is more common in SPDE literature.

Footnote:
\footnote{\textbf{[AI]} Tier 3 Note: $\mathcal{G}_t$ used for filtration; $\mathcal{F}_t$ more common in SPDE. 
Your choice is valid.}
```

---

#### 2. Inconsistent Formatting

**Example:**
```latex
Sentence 1: "Brownian motion $(W_t)_{t\geq 0}$"
Sentence 2: "Brownian motion $W_t$"

Issue: Inconsistent notation for same object.

Footnote:
\footnote{\textbf{[AI]} Tier 3 Note: Inconsistent: $(W_t)_{t\geq 0}$ vs $W_t$. Pick one for consistency.}
```

---

#### 3. Field-Specific Style

**Example:**
```latex
Sentence: "We prove that..."

Issue: Some journals prefer "It is proved that..." (passive voice)

Footnote:
\footnote{\textbf{[AI]} Tier 3 Note: Active voice ("We prove"). Some journals prefer passive. Check style guide.}
```

---

### Tier 3 Assessment Template

```latex
\footnote{\textbf{[AI]} Tier 3 Note: <Observation>. <Context>. <Optional suggestion>.}
```

**Examples:**
```latex
\footnote{\textbf{[AI]} Tier 3 Note: $\mathcal{G}_t$ for filtration; $\mathcal{F}_t$ more common. Valid choice.}
\footnote{\textbf{[AI]} Tier 3 Note: Active voice. Some journals prefer passive. Check style guide.}
```

---

## 📊 TIER DECISION TREE

```
Read sentence
│
├─ Contains undefined term? → Tier 1 Issue (ALWAYS flag)
│
├─ Contains citation? → Verify reference → Tier 1 if mismatch
│
├─ Logical gap? → Tier 1 Issue (ALWAYS flag)
│
├─ Ambiguous pronoun/quantifier? → Tier 2 Issue (flag if confident)
│
├─ Convoluted phrasing? → Tier 2 Suggestion (optional)
│
└─ Non-standard notation? → Tier 3 Note (only if VERY confident)
```

---

## 🎯 CONFIDENCE LEVELS

### High Confidence
- You're certain about the issue
- Clear violation of mathematical rigor
- Citation clearly doesn't match

**Action:** ALWAYS flag, recommend specific fix

---

### Medium Confidence
- You're reasonably sure
- Issue is somewhat subjective
- Multiple interpretations possible

**Action:** Flag, present as suggestion

---

### Low Confidence
- You're unsure
- Issue is stylistic preference
- Field-specific convention you're not expert in

**Action:** Mention briefly or skip

---

## ✅ ASSESSMENT CHECKLIST

Before writing each Tier assessment:

```
[ ] Tier level identified (1, 2, or 3)?
[ ] Confidence level assessed (High/Medium/Low)?
[ ] Problem clearly described?
[ ] Specific fix suggested (for Tier 1/2)?
[ ] Footnote concise (under 2 lines)?
```

---

## 📚 RELATED GUIDES

- `citation-verification.md` — How to verify references (Tier 1)
- `footnote-format.md` — How to write assessments
- `placement-examples.md` — Where to place footnotes
- `../AGENTS.md` — Main workflow

---

**Version:** 1.0 (2026-03-26)  
**Created:** Session reflection on tier evaluation consistency
