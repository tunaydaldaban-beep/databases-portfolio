# Shell replay

[Commands](shell.txt) · [Results](shell-output.txt)

In a fresh folder use the original module-01 generator, loader and queries.sql. Strip the first CSV line into body.csv, then feed shell.txt to `python -m apsw fresh.db`. The APSW shell uses .import without --skip. Its JSON output keeps numeric types, and insert mode emits executable statements. It lacks the standard shell's markdown and .once commands. The direct join on machine and timestamp matches 57,600 rows per machine. Backup and VACUUM INTO both gave 10,526,720 bytes. A new table with no deletes had little slack to reclaim.
