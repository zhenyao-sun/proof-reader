# Mathematical Questions Guide

**Purpose:** What hard questions to ask at each sentence—beyond typo detection.

---

## ⚠️ WHY THIS MATTERS

The difference between **shallow proofreading** (typo detection) and **deep proofreading** (mathematical verification) is the quality of questions you ask.

**Shallow questions:**
- "Is every word spelled correctly?"
- "Does this citation exist?"
- "Is there a `\label` for this `\ref`?"

**Deep questions:**
- "Does this claim actually follow from the previous sentence?"
- "Are the hypotheses of Theorem 1.4 satisfied in this context?"
- "Why is the ordinary branching term absent from the PDE?"
- "Is the $L^1$ convergence claim justified, or only convergence in probability?"

---

## 📋 QUESTION CATEGORIES BY SENTENCE TYPE

### For DEFINITION Sentences

**Ask:**
1. **Consistency:** "Does this match the definition in the cited reference?"
2. **Completeness:** "Are all necessary conditions stated? Are any extra conditions included?"
3. **Notation:** "Is the notation consistent with earlier usage in the paper?"
4. **Dependencies:** "Does this definition rely on objects that haven't been defined yet?"

**Example:**
```
Sentence: "We say $(Z_t)_{t>0}$ has the CDI property in $U$ if:
  (i) $Z_t(U) < \infty$ for all $t > 0$,
  (ii) $\lim_{t\downarrow 0} Z_t(U) = \infty$ in probability."

Questions to ask:
- ✅ Definition matches \cite{MR4698025} Definition 1.2?
- ✅ Condition (ii) uses "in probability"—is this the same as the paper's definition?
- ⚠️ Later theorems claim $L^1$ convergence—is this compatible?
```

---

### For CITATION Sentences

**Ask:**
1. **Existence:** "Does the cited theorem/lemma/proposition actually exist?"
2. **Match:** "Does the cited result's **hypothesis** match the current context?"
3. **Conclusion:** "Does the cited result's **conclusion** match the claim being made?"
4. **Notation:** "Are there notation differences that need to be noted?"

**Example:**
```
Sentence: "According to \cite{MR4698025}*{Theorem 1.4}, $Z_t(U)$ is finite a.s. 
iff $U \cap \operatorname{supp}(\Lambda, \mu)$ is bounded."

Questions to ask:
- ✅ Open MR4698025.pdf, find Theorem 1.4
- ✅ What are the hypotheses? (Initial trace $(\Lambda, \mu) \in \mathcal{T}$?)
- ✅ What is the conclusion? (Exactly "iff bounded"?)
- ⚠️ Their notation: $Y_t$ vs our $Z_t$—note the difference
```

**Verification Steps:**
1. Open the PDF
2. Find the exact theorem number
3. Read the **full** statement (hypothesis + conclusion)
4. Compare with the claim in the paper
5. Report: ✅ Verified / ⚠️ Partial / ❌ Mismatch

---

### For MATHEMATICAL CLAIM Sentences

**Ask:**
1. **Logical flow:** "Does this follow from the previous sentence/paragraph?"
2. **Mechanism:** "What is the mathematical reason this is true?"
3. **Approximation vs Exact:** "Is this an approximation or an exact statement?"
4. **Edge cases:** "Are there hidden assumptions (e.g., finite vs infinite initial population)?"

**Example:**
```
Sentence: "The CDI rate is independent of the ordinary branching mechanism $\Phi$."

Questions to ask:
- ✅ Why? What's the mechanism?
- ✅ Mean-field argument: near $t=0$, $v \to \infty$, so $\Psi(v) \sim v^2$ dominates $\Phi(v) \sim v$
- ⚠️ Is this rigorous for infinite initial population, or just heuristic?
- ⚠️ Check Lemma 1.8 for the actual proof
```

---

### For EQUATION/PDE Sentences

**Ask:**
1. **Term check:** "Does this equation have all necessary terms?"
2. **Sign check:** "Are the signs correct? (e.g., $+\frac{1}{2}\Delta$ vs $-\frac{1}{2}\Delta$)"
3. **Consistency:** "Does this match the cited reference's equation?"
4. **Limiting behavior:** "Does the equation have the right behavior as $t \to 0$ or $x \to \infty$?"

**Example:**
```
Sentence: "The CDI profile equation is:
  $\partial_t v = \frac{1}{2} \partial_x^2 v - \Psi(v), \quad v(0, \cdot) = (\Lambda, \mu).$"

Questions to ask:
- ✅ Why no $\Phi(v)$ term? Ordinary branching should contribute
- ✅ Sign check: $-\Psi(v)$ is correct (absorbing term)
- ⚠️ Initial condition $(\Lambda, \mu)$—is this well-defined for measures?
- ❓ Is this equation exact or a mean-field approximation?
```

---

### For TRANSITION Sentences

**Ask:**
1. **Logical bridge:** "Does this transition correctly summarize what came before?"
2. **Setup:** "Does this accurately preview what comes next?"
3. **Gap detection:** "Is there a logical gap between the previous result and the upcoming result?"

**Example:**
```
Sentence: "Having established the CDI property, we now characterize the CDI rates."

Questions to ask:
- ✅ Was CDI property actually established? (Check Theorem 1.4)
- ✅ Does "characterize" mean exact formula or bounds?
- ⚠️ What's the gap between "CDI holds" and "CDI rate is given by PDE solution"?
```

---

## 🔍 RED FLAGS (Always Investigate)

### 1. "Therefore" / "Thus" / "Hence" Without Justification

```latex
"X is bounded. Therefore, Y converges."
```
**Ask:** "What theorem connects X bounded to Y converging? Is there a missing lemma?"

---

### 2. Vague References

```latex
"It is well known that..."
"Standard arguments show..."
"A straightforward calculation gives..."
```
**Ask:** "What is the actual reference? Can I verify this claim?"

---

### 3. Missing Terms in Equations

```latex
"The equation is $\partial_t v = \frac{1}{2}\partial_x^2 v$."
```
**Ask:** "Where is the reaction term? Should there be a $-\Psi(v)$ term?"

---

### 4. Convergence Mode Mismatches

```latex
Sentence claims: "$L^1$ convergence"
Cited theorem: "Convergence in probability"
```
**Ask:** "Is $L^1$ convergence justified? Need uniform integrability?"

---

### 5. Notation Changes Without Warning

```latex
Page 5: $W_t$ is Brownian motion
Page 10: $B_t$ is Brownian motion (no warning)
```
**Ask:** "Is this a notation change? Should be explicitly stated."

---

## 📊 QUESTION CHECKLIST (Every Sentence)

Before writing your assessment, ask:

```
[ ] What is the mathematical claim of this sentence?
[ ] What did I actually verify (not just "checked")?
[ ] What concerns or questions do I have?
[ ] Is my confidence ✅/⚠️/❓/❌?
```

---

## 📚 EXAMPLES FROM REAL SESSIONS

### Example 1: Good Mathematical Questioning

**Sentence:**
```latex
"Theorem 1.6. The CDI rate is given by $\int_U v_t^{(\Lambda, \mu)}(x) dx$ where $v$ 
solves $\partial_t v = \frac{1}{2}\partial_x^2 v - \Psi(v)$."
```

**Good Assessment:**
```latex
\footnote{\textbf{[AI]} Claim: CDI rate = PDE solution integral. 
Verification: PDE matches \cite{MR1429263} (4.1) but $\Phi$ term omitted. 
Question 1: Why no $\Phi(v)$? Ordinary branching should contribute $\Phi(v)$ term. 
Question 2: Is this exact or mean-field approximation? 
Question 3: Initial trace $(\Lambda, \mu)$—is PDE well-posed for measure-valued data? 
⚠️ Plausible but needs justification.}
```

---

### Example 2: Shallow (Bad) Assessment

**Same Sentence:**
```latex
\footnote{\textbf{[AI]} Theorem: CDI rate characterization. Standard. No issues.}
```

**Why Bad:**
- No mathematical content
- No verification mentioned
- No questions asked
- False confidence ("No issues" when there are legitimate questions)

---

## 🎯 YOUR JOB

You are not a **typo detector**. You are a **mathematical reader** who:

1. **Reads carefully** — Every word, every symbol
2. **Questions deeply** — "Why is this true?" "What's the mechanism?"
3. **Verifies specifically** — Opens PDFs, reads theorems, quotes exact statements
4. **Admits uncertainty** — "❓ I'm not sure" is better than "✅ Verified" when you haven't actually verified

---

**Version:** 1.0 (2026-03-27)
**Purpose:** Replace shallow "No issues" with deep mathematical questioning
