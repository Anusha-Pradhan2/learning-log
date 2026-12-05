# Week 1 Day 4: Finding files (Bandit 4 → 7)

## New tools
- `man`: Man is a built-in Linux command that displays the manual page of a command. Every command has a manual page.
         command:
              <man find>
        -Use the arrow keys to scroll.
        -Type /word to search for a specific word.
        -Press n to jump to the next match.
        -Press q to quit.
- `*` (wildcard): * means "anything". For example:
                  -ls *.txt lists all files ending in .txt.
                  -ls file* lists every file whose name starts with file.

- `file`: The command "file <filename>" specifies what type of file it is. This tells you whether a file is plain text, a program or something else.

- `find`: It searches for files according to its properties. It is used when we know the properties of a file such as: size, type, owner, etc even when we don't know the file name.

- `2>/dev/null`: Hide error messages. This command redirects error messages (standard error) to /dev/null.

## Levels
### Level 4 → 5
- Problem: Find the only human-readable (text) file among multiple files in the inhere directory.
- Method:  I used `file` with a wildcard to check every file's type, then read the text file with `cat`:

          ```
          cd inhere

          file ./*

          cat ./<the text file>

          ```

### Level 5 → 6
- Problem: Find a file somewhere under the inhere directory that is 1033 bytes in size, not executable, and human-readable.
- Method: find . -size 1033c ! -executable -type f
- What I learned: I first tried `m`, but in `find`, `b` means 512-byte blocks and `M` means megabytes. The correct unit for bytes is `c`, which stands for "characters".

### Level 6 → 7
- Problem: Find a file on the server that is owned by user bandit7, group bandit6, and exactly 33 bytes in size.
- Method: find / -size 33c -user bandit7 -group bandit6 2>/dev/null
- My mistake: I used `.` in the command like a previous level instead of `/`. `.` didn't work because it means "here", my home folder. But the file was somewhere on the server. So to find the file from root, `/` is used.