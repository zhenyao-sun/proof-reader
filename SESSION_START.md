# Proof-Reading Session Start Protocol

**Version**: 1.0
**Purpose**: Ensure consistent, correct session initialization for every proofreading session

---

## ⚠️ NEVER Skip These Steps

When user says "continue proofreading" or similar, you **MUST** execute these steps **IN ORDER**:

### Step 1: Check Existing Session State
```bash
bash tools/proofreader-state.sh show
```
**Expected output**: JSON with file, line, last_update
**If no state**: Start fresh session with `bash tools/proofreader-state.sh init <file.tex>`

### Step 2: Check Git Status
```bash
git status
```
**Verify**:
- You're on the correct branch (usually `main`)
- No uncommitted changes in the target file
- If there are changes: ask user "Should I commit or reset these changes?"

### Step 3: Check for Existing AI Footnotes
```bash
bash tools/proofreader-state.sh check <file.tex>
```
**Expected**: `✅ Clear: No existing AI footnotes`
**If footnotes found**: 
- Run `git checkout <file.tex>` to reset
- Or ask user: "There's an existing AI footnote. Remove it?"

### Step 4: Confirm Starting Point with User
Ask the user:
```
📍 Resume proofreading from:
   • Last stopped: [Section X, Line N] (from proofread_notes.json)
   • Or start from: [a different location]

Confirm: "yes, resume from line N" or "start from [new location]"
```

**DO NOT proceed until user confirms.**

---

## Example Session Start

**User**: "Continue proofreading"

**You**:
```bash
# Step 1
bash tools/proofreader-state.sh show
# Output: {"file": "main.tex", "line": 450, ...}

# Step 2
git status
# Output: On branch main, nothing to commit

# Step 3
bash tools/proofreader-state.sh check main.tex
# Output: ✅ Clear: No existing AI footnotes

# Step 4 - Ask user
📍 Resume proofreading from:
   • Last stopped: Subsubsection Discussion of assumptions, Line 450
   • Or start from: [specify a different section/line]

Reply "yes" to resume from line 450, or tell me where to start.
```

**User**: "yes"

**You**: "Starting proofreading from line 451 (next sentence after line 450)..."

---

## After Each Sentence

After inserting a footnote and compiling:

```bash
# Run linter with WAIT mode
python3 tools/footnote-linter.py --wait <file.tex>

# This will output:
# 📝 AI footnote found at line N
# ⏸️  WAITING FOR USER CONFIRMATION
#    Reply: 'next', 'agree', 'discuss', 'stop'
#    [AI: DO NOT PROCEED UNTIL USER RESPONDS]
```

**Then STOP. Wait for user response.**

---

## After User Confirms ("agree" or "next")

1. Remove the footnote (direct edit)
2. Update state: `bash tools/proofreader-state.sh update <file.tex> <new_line>`
3. Read next sentence
4. Repeat workflow

---

## Common Mistakes to Avoid

| ❌ Wrong | ✅ Right |
|----------|----------|
| Skipping state check | Always run `proofreader-state.sh show` first |
| Not checking git | Always run `git status` before editing |
| Ignoring existing footnotes | Always run `proofreader-state.sh check` |
| Proceeding without user confirmation | WAIT for explicit "yes" or "next" |
| Multiple footnotes at once | ONE footnote at a time, WAIT after each |
| Not updating state after each sentence | Run `proofreader-state.sh update` after every sentence |

---

## Quick Reference Card

```
Session Start:
1. bash tools/proofreader-state.sh show
2. git status
3. bash tools/proofreader-state.sh check <file.tex>
4. Ask user to confirm starting point

For Each Sentence:
1. Read sentence
2. Assess internally
3. Insert footnote → Compile → Skim
4. python3 tools/footnote-linter.py --wait <file.tex>
5. ⏸️ WAIT for user response

After User Confirms:
1. Remove footnote
2. bash tools/proofreader-state.sh update <file.tex> <new_line>
3. Next sentence
```

---

## Related Files

| File | Purpose |
|------|---------|
| `tools/proofreader-state.sh` | Session state management |
| `tools/footnote-linter.py` | Footnote quality check + WAIT protocol |
| `tools/update-proofread-notes.py` | Auto-update proofread_notes.json |
| `tools/pdf-page-mapper.py` | Map PDF pages to TeX lines (approximate) |
| `tools/latex-compile.sh` | Compile LaTeX with error handling |
| `tools/skim-forward-search.sh` | Skim forward search wrapper |
