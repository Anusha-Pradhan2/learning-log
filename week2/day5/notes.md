## allowlist and blocklist
An allowlist accepts only known-good values, so anything unexpected is rejected. A blocklist only rejects known-bad values, and attackers can find one that isn't on the list.

* coke.py
   bug:
```python
if insert == 25 or 10 or 5:
```

This looks right in English, but Python reads it as three separate checks:

insert == 25
10
5

And in Python, any non-zero number counts as True. So 10 on its own is always true, which makes the whole condition always true. The machine accepts every coin, including 3 cents. That breaks the allowlist, the security point of this problem.

Every side of an "or" must be a complete comparison.
