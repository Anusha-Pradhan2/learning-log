## for vs while
*for is used when you're going through a known set of items: each character, each line, each number in range().

    ```python
    for letter in "Hi5":
        print(letter)
    ```    

This prints H, then i, then 5, one per line. A string is a sequence of characters, so for visits each one

*while is used when you don't know how many times you'll repeat: "keep asking until the user types a valid password".

```python
    count = 3
    while count > 0:
        print(count)
        count = count - 1
```

This prints 3, 2, 1. Warning: if you forget count = count - 1, the condition never becomes false, and you get an infinite loop. Stop one with Ctrl + C.

## Why the counters go before the loop
The counters must go before the loop because if we initialize the counters inside the loop, they will reset to 0 every time the loop repeats.

## getpass
getpass is a security tip for the password to be hidden while typing. so that anyone behind from me couldn't see it.

```python
from getpass import getpass

password = getpass("Password: ")
```