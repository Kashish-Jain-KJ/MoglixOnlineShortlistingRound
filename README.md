# Moglix Online Shortlisting Round

This repository contains my Python solution for the **Moglix Online Shortlisting Round** programming assignment.

---

## Repository Structure

```
MoglixOnlineShortlistingRound/
│
├── README.md
├── solution.py
└── test_solution.py
```

- **solution.py** - Contains the implementation of the solution.
- **test_solution.py** - Contains sample test cases to validate the solution.
- **README.md** - Problem description, approach, complexity analysis, and execution instructions.

---

## Problem Statement

Given a string containing only the characters `'('` and `')'`, return the length of the **longest valid (well-formed) parentheses substring**.

### Example 1

**Input**

```
(()
```

**Output**

```
2
```

**Explanation**

The longest valid parentheses substring is `"()"`.

---

### Example 2

**Input**

```
)()())
```

**Output**

```
4
```

**Explanation**

The longest valid parentheses substring is `"()()"`.

---

### Example 3

**Input**

```

```

**Output**

```
0
```

**Explanation**

The longest valid parentheses substring is `""`.

---

## Solution Approach

The solution uses a **stack-based algorithm** to efficiently compute the longest valid parentheses substring in a single pass.

1. Store **indices** instead of characters.
2. Initialize the stack with **-1**, which acts as the boundary before the string begins.
3. Push the index of every opening parenthesis `'('`.
4. For every closing parenthesis `')'`, pop one index from the stack.
5. If the stack becomes empty, push the current index as the new invalid boundary.
6. Otherwise, compute the current valid substring length as:

```
currentIndex - stack[-1]
```

Keep track of the maximum length throughout the traversal.

---

## Why This Approach?

This approach processes the string **only once**, making it highly efficient.

Using indices instead of characters allows the algorithm to directly calculate the length of every valid substring without rescanning previous characters. The initial `-1` acts as a virtual boundary, correctly handling valid substrings that begin at index `0`.

Since each index is pushed and popped at most once, the algorithm achieves **linear time complexity**, making it suitable for the given constraint of up to **30,000 characters**.

---

## Complexity Analysis

| Complexity | Value |
|------------|-------|
| Time Complexity | **O(n)** |
| Space Complexity | **O(n)** |

Where **n** is the length of the input string.

---

## How to Run

Clone the repository:

```bash
git clone https://github.com/Kashish-Jain-KJ/MoglixOnlineShortlistingRound.git
```

Navigate to the repository:

```bash
cd MoglixOnlineShortlistingRound
```

Run the solution:

```bash
python solution.py
```

Run the test cases:

```bash
python test_solution.py
```

---

## Sample Run

**Input**

```
)()())
```

**Output**

```
Length of longest valid parentheses substring: 4
```

---

## Test Cases

Some of the test cases included are:

| Input | Expected Output |
|--------|-----------------|
| `""` | `0` |
| `"("` | `0` |
| `")"` | `0` |
| `"()"` | `2` |
| `"(()"` | `2` |
| `")()())"` | `4` |
| `"((()))"` | `6` |
| `"()()"` | `4` |
| `"()(())"` | `6` |
| `"(()())"` | `6` |
| `"()(()"` | `2` |
| `"((((("` | `0` |
| `")))))"` | `0` |

---

## Programming Language

- **Python 3**

---

## Author

**Kashish Jain**