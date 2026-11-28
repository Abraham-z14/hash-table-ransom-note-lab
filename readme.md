
# Lab: Hash Tables – Ransom Note Construction

**Lab GitHub Repo**: [Hash Tables – Ransom Note](https://github.com/learn-co-curriculum/hash-table-ransom-note-lab)

---

## Overview

This lab demonstrates the use of hash tables to determine whether a ransom note can be constructed using characters from a magazine. Each available character can only be used once.

This is a practical application of frequency counting and fast lookup using key-value data structures. Hash tables are commonly used in caching, text indexing, inventory management, and data validation.

---

## Task 1: Define the Problem

1. Return True if ransomNote can be constructed using magazine characters.
2. Return False if any required character is missing or depleted.
3. Use a Python dictionary to track character counts.

---

## Task 2: Determine the Design

### Project Files

- `ransom_note.py` — Hash table implementation.
- `test_ransom_note.py` — Provided test suite.
- `readme.md` — Project documentation.
- `.gitignore` — Excludes generated Python files.

### Function

`can_construct(ransomNote: str, magazine: str) -> bool`

Returns a Boolean indicating whether the target string can be constructed from the available characters.

---

## Task 3: Develop, Test, and Refine the Code

### Setup

Requirements:

- Python 3.8 or newer.
- Git.
- No external Python dependencies.

Clone the repository:

```bash
git clone https://github.com/Abraham-z14/hash-table-ransom-note-lab.git
cd hash-table-ransom-note-lab
```

Open the project in VS Code or another Python-compatible IDE.

### Implementation

1. Create an empty dictionary.
2. Count every available character in the magazine.
3. Iterate through each character in the ransom note.
4. Return False immediately if a required character is unavailable.
5. Decrement the available count after using a character.
6. Return True when all required characters have been matched.

### Example

```python
from ransom_note import can_construct

print(can_construct("aa", "aab"))  # True
print(can_construct("aa", "ab"))   # False
print(can_construct("abc", "cba")) # True
```

### Run Tests

Execute the provided test suite:

```bash
python3 test_ransom_note.py
```

Expected result:

```
All tests passed!
```

### Git Workflow

1. Create a feature branch.
2. Implement and test the solution.
3. Commit the changes.
4. Push the feature branch to GitHub.
5. Open a pull request.
6. Merge into master after review.

---

## Task 4: Document and Maintain

### Algorithm Complexity

- Average time complexity: O(n + m)
- Auxiliary space complexity: O(k)
- Average dictionary lookup complexity: O(1)

Where:

- n is the magazine length.
- m is the ransom note length.
- k is the number of distinct magazine characters.

### Edge Cases

The implementation handles:

- Empty strings.
- Missing characters.
- Repeated characters.
- Case-sensitive matching.
- Spaces and punctuation.
- Unicode characters.
- Large input strings.

### Verification Results

- All 14 supplied test scenarios passed.
- Empty string handling verified.
- Case sensitivity verified.
- Character depletion verified.
- Special characters and Unicode verified.
- Large input stress tests with 100,000 characters passed.

The original test suite remains unchanged.

### Maintenance

- Keep function documentation and comments accurate.
- Remove unnecessary debug output.
- Run tests after modifying the implementation.
- Exclude generated Python files using .gitignore.

---

## Submission

- Push the completed implementation to GitHub.
- Merge the feature branch into master.
- Submit the repository link through Canvas using CodeGrade.
