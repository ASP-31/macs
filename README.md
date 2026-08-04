# 🔎 Git Detective: Break It, Fix It, Explain It

**MACS Tech Team Recruitment Submission**  
**Author**: Arjun S Pai  
**Repository**: `git-detective`  

---

## 📌 Project Overview

This repository is a hands-on demonstration of creating, diagnosing, resolving, and explaining **four real-world Git failure scenarios**. Rather than using complex artificial setups, this project uses a simple, practical Python CLI application (`Student Grade Calculator`) to clearly highlight Git mechanics, internal states (Working Tree, Index/Staging Area, Commit Graph), and recovery workflows.

### Project Structure
```text
git-detective/
├── main.py                   # Main CLI entry point
├── helpers.py                # Grade calculation and string formatting functions
├── stats.py                  # Statistical calculations (median)
├── config.env.example        # Safe configuration template
├── .gitignore                # Untracked files rules (ignores config.env)
├── evidence/                 # Terminal output logs captured BEFORE fixes
│   ├── scenario_1_merge_conflict.txt
│   ├── scenario_2_wrong_commit.txt
│   ├── scenario_3_deleted_file.txt
│   └── scenario_4_wrong_branch.txt
└── README.md                 # Complete documentation & explanations
```

---

## 🧪 Demonstrated Scenarios

| # | Scenario | Failure Trigger | Git Fix / Resolution | Primary Commands Used |
|---|---|---|---|---|
| **1** | **Merge Conflict** | Concurrent edits to `helpers.py` on `main` & `feature/bonus-points` | Manual resolution of markers, staged & committed | `git merge`, `git status`, `git commit` |
| **2** | **Accidentally Committed Secret** | Staged & committed `config.env` with private secrets | Soft reset commit, untracked file, added `.gitignore` & template | `git reset --soft`, `git rm --cached`, `git commit` |
| **3** | **Accidentally Deleted Tracked File** | Removed `helpers.py` from working directory | Restored file state directly from index | `git restore` |
| **4** | **Work Done on Wrong Branch** | Created new feature file `stats.py` on `main` branch | Stashed uncommitted work, created `feature/stats`, popped stash | `git stash -u`, `git checkout -b`, `git stash pop` |

---

## 🔍 Detailed Breakdown of Scenarios

---

### Scenario 1: Merge Conflict (Branching & Concurrency)

#### 1. What Happened
Two developers (or concurrent features) modified the `calculate_total()` signature and implementation in `helpers.py` on separate branches (`main` and `feature/bonus-points`). When attempting to merge `feature/bonus-points` into `main`, Git detected non-overlapping edits on the exact same lines and halted the merge.

#### 2. How it Was Created
```bash
# On feature/bonus-points
git checkout -b feature/bonus-points
# (edit helpers.py to add bonus parameter)
git commit -am "feat: add bonus calculation in helpers"

# On main
git checkout main
# (edit helpers.py to add penalty parameter on the exact same lines)
git commit -am "feat: add penalty handling in helpers"

# Trigger merge conflict
git merge feature/bonus-points
```

#### 3. Terminal Output BEFORE Fix
```text
Auto-merging helpers.py
CONFLICT (content): Merge conflict in helpers.py
Automatic merge failed; fix conflicts and then commit the result.

On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   helpers.py

--- helpers.py with conflict markers ---
"""
Helper functions for calculation and formatting.
"""

<<<<<<< HEAD
def calculate_total(numbers, penalty=0):
    return sum(numbers) - penalty
=======
def calculate_total(numbers, bonus=5):
    return sum(numbers) + bonus
>>>>>>> feature/bonus-points

def format_result(name, score):
    return f"Student: {name} | Average Score: {score:.2f}"
```

#### 4. How it Was Resolved
1. Inspected conflict markers in `helpers.py`.
2. Unified both features cleanly by accepting both `bonus` and `penalty` arguments:
```python
def calculate_total(numbers, bonus=0, penalty=0):
    return sum(numbers) + bonus - penalty
```
3. Staged the resolved file and committed the merge:
```bash
git add helpers.py
git commit -m "Merge branch 'feature/bonus-points': resolve conflict in calculate_total"
```

#### 5. What Git Actually Did
Git performed a **three-way merge** using the common base commit, `HEAD` (main), and `feature/bonus-points`. Because edits touched identical line ranges, Git paused in an **unmerged state** (`MERGING`), updated the Index with stage 1 (base), stage 2 (ours), and stage 3 (theirs) versions, and inserted conflict markers into the working tree. Running `git add` notified Git that the conflict was resolved by combining stage versions into stage 0 (normal index state).

---

### Scenario 2: Accidentally Committed a Wrong/Sensitive File (`config.env`)

#### 1. What Happened
A sensitive environment file `config.env` containing database credentials and secret API keys was accidentally committed to the local repository history.

#### 2. How it Was Created
```bash
# Created config.env with secrets
git add config.env
git commit -m "add config environment settings"
```

#### 3. Terminal Output BEFORE Fix
```text
commit ab869927e93fcfb63b79cecf5867c1972d33ef32
Author: Arjun S Pai <asp31.2006@gmail.com>
Date:   Tue Aug 4 12:01:26 2026 +0530

    add config environment settings

 config.env | 2 ++
 1 file changed, 2 insertions(+)
```

#### 4. How it Was Resolved
1. Undid the latest commit while preserving all working directory changes:
```bash
git reset --soft HEAD~1
```
2. Untracked `config.env` from Git index without deleting the local file:
```bash
git rm --cached config.env
```
3. Created a `.gitignore` file to ensure `config.env` is never accidentally tracked again:
```text
config.env
*.env
```
4. Created a safe template `config.env.example` with dummy values for other developers.
5. Staged `.gitignore` and `config.env.example` and committed cleanly:
```bash
git add .gitignore config.env.example
git commit -m "add .gitignore and safe config template"
```

#### 5. What Git Actually Did
- `git reset --soft HEAD~1`: Repointed the `HEAD` ref and current branch pointer back to the parent commit without modifying the Index or Working Tree.
- `git rm --cached`: Removed the object reference of `config.env` from the Git Index while keeping the physical file on disk.

---

### Scenario 3: Accidentally Deleted a Tracked File (`helpers.py`)

#### 1. What Happened
`helpers.py` was accidentally deleted from the working directory using shell commands (`rm` / `Remove-Item`) before any commit occurred.

#### 2. How it Was Created
```bash
Remove-Item helpers.py
git status
```

#### 3. Terminal Output BEFORE Fix
```text
On branch main
Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	deleted:    helpers.py

no changes added to commit (use "git add" and/or "git commit -a")
```

#### 4. How it Was Resolved
Restored `helpers.py` immediately from the Git Index back to the working directory:
```bash
git restore helpers.py
```

#### 5. What Git Actually Did
`git restore <file>` copied the blob content recorded in the Git Index (Staging Area) for `helpers.py` back into the working directory tree, completely discarding the uncommitted deletion.

---

### Scenario 4: Work Done on the Wrong Branch (`git stash` workflow)

#### 1. What Happened
A new feature script `stats.py` was being authored on the `main` branch instead of a dedicated feature branch (`feature/stats`).

#### 2. How it Was Created
```bash
# Currently on branch main
# Created new uncommitted feature file stats.py
git status
```

#### 3. Terminal Output BEFORE Fix
```text
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	stats.py

nothing added to commit but untracked files present (use "git add" to track)
```

#### 4. How it Was Resolved
1. Stashed the working directory changes (including untracked files):
```bash
git stash -u
```
2. Created and switched to the target feature branch:
```bash
git checkout -b feature/stats
```
3. Re-applied the stashed changes onto `feature/stats`:
```bash
git stash pop
```
4. Staged and committed on `feature/stats`:
```bash
git add stats.py
git commit -m "feat: add grade median calculation in stats.py"
```
5. Merged `feature/stats` cleanly into `main`:
```bash
git checkout main
git merge feature/stats
```

#### 5. What Git Actually Did
- `git stash -u` created two commit objects representing the working tree state (including untracked files `-u`) and pushed them onto the local stash stack (`refs/stash`).
- `git checkout -b feature/stats` created a new branch ref pointing to the current commit and updated `HEAD`.
- `git stash pop` restored the top stash commit state onto the new working tree and dropped the entry from `refs/stash`.

---

## 🌳 Git Commit Graph & History

Executing `git log --graph --oneline --all` displays the clean, logical timeline of branches and merge resolutions in this repository:

```text
* 6746fb3 (HEAD -> main) docs: add terminal evidence logs
* 9b19fc4 (feature/stats) feat: add grade median calculation in stats.py
* 2f152ba add .gitignore and safe config template
*   0c98790 Merge branch 'feature/bonus-points': resolve conflict in calculate_total
|\  
| * 7875887 (feature/bonus-points) feat: add bonus calculation in helpers
* | 25658eb feat: add penalty handling in helpers
|/  
* 7819072 Initial commit: Add student grade calculator app
```

---

## 📚 Technical Git Commands Reference

Here is a quick summary of what the Git commands used in this assignment do under the hood:

- **`git init`**: Initializes `.git/` directory structure containing `objects/`, `refs/`, `HEAD`, and `index`.
- **`git status`**: Compares differences between `HEAD`, Index (staging area), and the Working Tree.
- **`git add`**: Reads files from the working tree, hashes content into SHA-1/SHA-256 blobs under `.git/objects/`, and updates the Index cache.
- **`git commit`**: Takes a snapshot of the current Index tree, creates a commit object pointing to root tree object and parent commit(s), and advances current branch reference.
- **`git merge <branch>`**: Joins two or more commit histories. Creates a merge commit if history has diverged; performs fast-forward if no divergence exists.
- **`git reset --soft HEAD~1`**: Moves `HEAD` pointer back by 1 commit. Leaves Index and Working Tree completely untouched.
- **`git rm --cached <file>`**: Removes file path entry from the Index while preserving the physical file in working directory.
- **`git restore <file>`**: Overwrites specified file in working directory with the version currently in the Index.
- **`git stash -u`**: Saves untracked and modified workspace state onto stash storage stack and reverts working directory to `HEAD`.
- **`git stash pop`**: Applies top item from stash stack to working tree and removes it from stash ref log.

---

## 🏃 How to Run & Verify

```bash
# Clone or navigate to the repository
cd git-detective

# Execute the application
python main.py

# Inspect Git commit history graph
git log --graph --oneline --all

# Inspect raw terminal evidence files
ls evidence/
```

---
*Created for MACS Tech Team recruitment evaluation.*
