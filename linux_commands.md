# Q1 — Linux Commands and System Documentation

## 1. Basic Linux commands

| Command | Purpose |
|---|---|
| `pwd` | Shows the current working directory |
| `ls` | Lists files and directories |
| `whoami` | Shows the current username |
| `date` | Shows the current date and time |
| `cal` | Displays a calendar (if installed) |
| `uname -a` | Shows kernel and system information |
| `hostname` | Shows the machine's host name |
| `mkdir folder` | Creates a directory |
| `touch file.txt` | Creates an empty file |
| `cat file.txt` | Displays file contents |
| `clear` | Clears the terminal screen |
| `cd folder` | Changes to a directory |
| `cd ..` | Moves to the parent directory |
| `ls -l` | Lists files in long format |

## 2. System information

Run these commands to inspect the current system:

```bash
hostname
uname -a
whoami
pwd
date
df -h
free -h
```

## 3. File and directory management

```bash
mkdir test
cd test
touch file.txt
printf 'Linux file management practice\n' > file.txt
cat file.txt
ls -la
cd ..
```

## 4. Capturing actual command outputs

Run the included capture script:

```bash
bash Linux/capture_system_info.sh
```

It saves actual output from the machine where it is executed to
`Linux/command_outputs.txt`. Do not replace the captured output with invented
sample values. Add a terminal screenshot to `Screenshots/`.
