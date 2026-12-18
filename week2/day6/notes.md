# Linux permissions
Every file and folder in Linux has rules saying who can do what with it: read it, change it, or run it.

*** keys for the permission:
    r (read): can look inside
    w (write): can change things
    x (execute): can run it, if it's a program

    Example:

    -rwxr-xr--

    This permission string is divided into four parts:

    - | rwx | r-x | r--
        User  Group Others

    * - → Indicates that it is a regular file.

    * rwx → Owner can read, write and execute.

    * r-x → Group members can read and execute.

    * r-- → Others can only read.

# Why Can We Read /etc/passwd but Not /etc/shadow?
/etc/passwd gives others a permission to read but /etc/shadow doesn't give any permission to others as it contains sensitive authentication data like hashes and passwords.

# Changing File Permissions Using chmod
Initially, my password file had these permissions:

-rw-r--r--, which means Owner could read and write, group could read and others could read.
This was not secure so i changed the permission using "chmod 600 password.txt". So, now the permission became:

-rw-------, which gives no any permission to group and other. Only the owner get the permission to read and write.

## Understanding chmod +x
The x permission allows a file to be executed.

Suppose I created a shell script called: hello.sh
Its initial permissions did not include execute permission.
When I tried: ./hello.sh
It failed because the file did not have execute permission.

The Fix:
I added execute permission using:
"chmod +x hello.sh"
Now I could execute the script: ./hello.sh

## Mistake
`-rwxr-xr--` In this example, i thought group only has the permission to execute while it also has the permission to read because at first i didn't get the concept of dividing it into four parts.

# Bandit 7 - 8
## Method
    wc -l data.txt
    grep "millionth" data.txt
    