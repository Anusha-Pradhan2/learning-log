SSH (Secure Shell) is a cryptographic network protocol that lets you securely connect to and control a remote computer over an unsecured network, like the internet. SSH let's user to login to the another commputer over the internet and use it's terminal as if he/she is sitting in front of it.

## How I connected:
ssh bandit0@bandit.labs.overthewire.org -p 2220

- `bandit0` is the username (one per level).
- `bandit.labs.overthewire.org` is the server's address.
- `-p 2220` connects on port 2220.
- `exit` logs out and returns to my own computer.

## Levels

### Level 0 → 1
- **Problem:** The password for the next level was stored in a file in the home directory.
- **What happened:** At first I was confused and searched for the password on my own laptop. Later I realised the file was on the Bandit server, not on my computer.
- **Solution:** I used `ls` to list the files and `cat` to read the file.
- **Lesson:** Always check the prompt to know which machine I am working on.

### Level 1 → 2
- **Problem:** The file was named `-`, and `cat -` did not work.
- **What happened:** Honestly, I had to search online for this one.
- **Solution:** `cat ./-`
- **Why it works:** (In Linux, a single - tells cat to read from standard input instead of from a file, which makes the terminal look like it is hanging. Writing ./- turns it into a path to a file named - in the current folder, so cat reads the file.)

### Level 2 → 3
- **Problem:** The file name started with dashes and contained spaces.
- **What happened:** I used the same `./` idea from the previous level by myself, and added quotation marks to keep the words of the file name together.
- **Solution:** `cat ./"<file name>"`
- **Lesson:** Two ideas can be combined: `./` for names starting with `-`, and quotes for names with spaces.

### Level 3 → 4
- **Problem:** The password was in a hidden file inside the `inhere` folder.
- **Solution:** I used `ls` to find the folder, `cd` to enter it, `ls -la` to show hidden files, and `cat` to read the password.
- **Lesson:** Hidden files start with a dot. `ls -la` shows them, while plain `ls` does not.

## Security rule I followed

I saved the Bandit passwords in a private file outside my repository, so they are never pushed to GitHub.

## Next

Bandit levels 4 → 7.