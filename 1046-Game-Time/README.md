# Beecrowd 1046 - Game Time

A clean and verified solution for Beecrowd Problem 1046 using Python 3.

---

### Overview

| Attribute | Details |
| :--- | :--- |
| **Problem ID** | 1046 |
| **Problem Name** | Game Time |
| **Platform** | Beecrowd (URI Online Judge) |
| **Category** | Beginner |
| **Language** | Python 3 |

---

### Task Summary

The program reads two integer values representing the start hour and end hour of a game on a 24-hour clock.

Evaluation & Output Rules:
* Calculate the total duration of the game in hours, accounting for games that start on one day and finish on the next.
* The minimum duration is 1 hour and the maximum duration is 24 hours.
* Print the formatted message in Portuguese: `O JOGO DUROU X HORA(S)`.

---

### Logic & Implementation

1. **Input Parsing:** Reads two integer numbers representing `start` and `end` hours from a single line using `map(int, input().split())`.
2. **Modular Arithmetic Calculation:** Computes elapsed time across a 24-hour cycle using modular arithmetic:

```text
duration = (end - start + 24) % 24
```

3. **Full-Day Edge Case:** When `start` equals `end`, the modulo expression evaluates to `0`. A conditional check adjusts `duration` to `24` to reflect a full 24-hour game.
4. **Structured Output:** Prints the calculated duration inside the required Portuguese output template.

---

### Source Code

```python
# get start and end time from user
start, end = map(int, input().split())

# calculate duration
duration = (end - start + 24) % 24
if duration == 0:
    duration = 24

# print result
print(f'O JOGO DUROU {duration} HORA(S)')
```
