# Citation Verification Guide

**Purpose:** Step-by-step workflow for verifying citations in proofreading.

---

## ⚠️ WHY THIS MATTERS

From session 2026-03-26, the AI repeatedly failed to verify citations before assessing them. This is a **Tier 1 Formal Correctness** issue.

**Rule:** EVERY sentence with `\cite{}` requires verification BEFORE assessment.

**New in v8.0:** Always disclose verification status using ✅/⚠️/❓/❌ and **quote exact statements** from the source.

---

## 📋 VERIFICATION WORKFLOW

### Step 1: Identify the Citation

```latex
Sentence: "According to \cite{MR4698025}*{Theorem 1.4}, Z_t(U) is finite..."
                          ↑
                    Citation key
```

Extract:
- Citation key: `MR4698025`
- Specific claim: `Theorem 1.4`
- What's being claimed: `Z_t(U) is finite iff...`

---

### Step 2: Find the Reference

**Option A: Check bibliography in main.tex**
```bash
grep -A 10 "bib{MR4698025}" main.tex
```

**Option B: Find PDF in Refrences/ folder**
```bash
ls Refrences/ | grep MR4698025
# Output: MR4698025.pdf
```

---

### Step 3: Extract Relevant Content

```python
import fitz

doc = fitz.open('Refrences/MR4698025.pdf')
text = ''

# Search for the specific theorem/claim
for i, page in enumerate(doc):
    page_text = page.get_text()
    if 'Theorem 1.4' in page_text:
        # Extract theorem + surrounding context
        text += page_text
        break

print(text)
```

**What to look for:**
- The exact theorem statement
- Conditions/hypotheses
- Conclusion

---

### Step 4: Compare Claims

| Sentence Claim | Reference Says | Match? | Confidence |
|----------------|----------------|--------|------------|
| "Z_t(U) finite iff U ∩ supp bounded" | "Y_t(U) < ∞ a.s. iff U ∩ supp(Λ,μ) bounded" | ✅ Yes (notation differs) | ✅ Verified |
| "Theorem 1.4 states X" | Theorem 1.4 states Y | ❌ No | ❌ Issue |
| "Proved in [cite]" | No proof, just stated | ⚠️ Partial | ⚠️ Partial |
| Could not find theorem | — | ❓ Unknown | ❓ Uncertain |

---

### Step 5: Write Assessment with Confidence Level

**✅ Verified (exact match):**
```latex
\footnote{\textbf{[AI]} Citation: Claims \cite{MR4698025} Theorem 1.4(v) proves $L^1$ 
convergence. Verification: Opened PDF, theorem on p.12 states 
$(\int_U v_t)^{-1} Y_t(U) \to 1$ in $L^1$. Match: Exact. Our $Z_t$ = their $Y_t$ 
(notation). ✅ Verified.}
```

**⚠️ Partial (related but not exact):**
```latex
\footnote{\textbf{[AI]} Citation: Claims \cite{MR4698025} Theorem 1.4 proves finiteness. 
Verification: Theorem 1.4 states finiteness under additional hypothesis (bounded initial 
trace). Our case: infinite initial trace. Match: Partial—hypothesis may not apply. 
⚠️ Partial—check hypothesis applicability.}
```

**❓ Uncertain (could not verify):**
```latex
\footnote{\textbf{[AI]} Citation: Claims \cite{MR4698025} Theorem 1.4(v) proves $L^1$ 
convergence. Verification: Searched MR4698025.pdf for "Theorem 1.4" and "$L^1$" but 
could not locate exact statement. ❓ Not verified—please manually check.}
```

**❌ Issue (mismatch):**
```latex
\footnote{\textbf{[AI]} Citation Issue: Claims \cite{MR4698025} Theorem 1.4 proves $L^1$ 
convergence. Verification: Theorem 1.4 actually proves convergence in probability, not 
$L^1$. $L^1$ requires uniform integrability (see Remark 1.6). ❌ Mismatch—revise claim.}
```

---

### Step 5: Write Assessment

**✅ Verified (claim matches):**
```latex
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Theorem 1.4 verified. Accurate. No issues.}
```

**⚠️ Partially verified (related but not exact):**
```latex
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Theorem 1.4 related but notation differs (Y_t vs Z_t). Claim consistent. No issues.}
```

**❌ Mismatch (claim doesn't match):**
```latex
\footnote{\textbf{[AI]} Citation Issue: \cite{MR4698025} Theorem 1.4 states X, not Y. Claim incorrect. Recommend: revise or check reference.}
```

---

## 📝 EXAMPLES

### Example 1: Successful Verification

**Sentence:**
```latex
This property was studied by \cite{MR2162813} for LCBM on the circle $\mathbb T$.
```

**Verification Steps:**
1. Open `Refrences/MR2162813.pdf`
2. Read abstract: "This paper concerns... on the circle T = [0,1) mod(1)"
3. ✅ Claim verified

**Footnote:**
```latex
\footnote{\textbf{[AI]} Citation: \cite{MR2162813} studies coalescing Brownian particles on circle T (p.1). Verified. No issues.}
```

---

### Example 2: Partial Match

**Sentence:**
```latex
The result follows from \cite{MR4698025}*{Lemma 2.3}.
```

**Verification Steps:**
1. Open `Refrences/MR4698025.pdf`
2. Find Lemma 2.3
3. Lemma 2.3 proves similar result but with different assumptions
4. ⚠️ Partially verified

**Footnote:**
```latex
\footnote{\textbf{[AI]} Citation: \cite{MR4698025} Lemma 2.3 related but assumes X. Current claim uses Y. Partially verified.}
```

---

### Example 3: Mismatch

**Sentence:**
```latex
Theorem 1.4 of \cite{MR4698025} proves uniqueness.
```

**Verification Steps:**
1. Open `Refrences/MR4698025.pdf`
2. Read Theorem 1.4
3. Theorem 1.4 is about existence, NOT uniqueness
4. ❌ Mismatch

**Footnote:**
```latex
\footnote{\textbf{[AI]} Citation Issue: \cite{MR4698025} Theorem 1.4 proves existence, not uniqueness. Claim incorrect. Check reference.}
```

---

## 🛠️ TOOLS

### Quick PDF Text Extraction
```bash
python3 -c "
import fitz
doc = fitz.open('Refrences/MR4698025.pdf')
for i in range(len(doc)):
    text = doc[i].get_text()
    if 'Theorem 1.4' in text:
        print(f'Page {i+1}:')
        print(text[:1000])
"
```

### Search All References
```bash
# Find which PDF contains specific theorem
for pdf in Refrences/*.pdf; do
    python3 -c "
import fitz
doc = fitz.open('$pdf')
for i, page in enumerate(doc):
    if 'Theorem 1.4' in page.get_text():
        print('$pdf: Page', i+1)
"
done
```

---

## ✅ CHECKLIST

Before assessing any sentence with `\cite{}`:

```
[ ] Citation key identified
[ ] PDF located in Refrences/
[ ] Relevant section extracted (theorem, lemma, etc.)
[ ] Claim compared to reference content
[ ] Match status determined (✅ / ⚠️ / ❌)
[ ] Footnote includes verification result
```

---

## 🚨 COMMON MISTAKES

| Mistake | What Happened | Fix |
|---------|--------------|-----|
| **Assumed accuracy** | Didn't open PDF, trusted author | ALWAYS open and read |
| **Skimmed too fast** | Missed key differences | Read full theorem statement |
| **Notation confusion** | Y_t vs Z_t, different symbols | Check mathematical equivalence |
| **Wrong theorem** | Checked Theorem 1.3 instead of 1.4 | Verify theorem number |

---

## 📚 RELATED GUIDES

- `tier-evaluation.md` — Tier 1 Formal Correctness
- `footnote-format.md` — How to write assessments
- `../AGENTS.md` — Main workflow

---

**Version:** 1.0 (2026-03-26)  
**Created:** Session reflection on citation verification failures
