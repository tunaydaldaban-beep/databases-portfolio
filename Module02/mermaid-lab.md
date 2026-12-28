# Which rules survive the diagram?

## A useful junction

Redrawn from the [contract](corrected-schema.sql). A job can have no part lines. Each recorded line needs both parents.

```mermaid
erDiagram
 MACHINE ||--o{ MAINT_JOB : receives
 TECHNICIAN ||--o{ MAINT_JOB : performs
 MAINT_JOB ||--o{ JOB_PART : includes
 PART ||--o{ JOB_PART : appears
 JOB_PART {
   int job_id PK,FK
   string part_no PK,FK
 }
```

## An unusual self-reference

A variation on the technician table inspired by [SQLite self-referential relationships](https://www.sqlite.org/foreignkeys.html). A supervisor works in the same organisation. A nullable supervisor key allows a root and still permits cycles unless another check prevents them.

```mermaid
erDiagram
 TECHNICIAN o|--o{ TECHNICIAN : supervises
```

## A misleading shortcut

A deliberately flawed reading of the job table. A one-to-one edge would rule out a technician performing two jobs. The fixture shows two jobs for technician 1 and none for technician 2.

```mermaid
erDiagram
 TECHNICIAN ||--|| MAINT_JOB : performs
```

[Round trip](roundtrip.py) · [Results](roundtrip.txt). Both schemas yielded four FK edges and identical child counts on a controlled fixture. The reconstruction lost the price check, allowing a negative price. Even perfect agreement on observed counts cannot establish uniqueness. Inspect UNIQUE and NOT NULL separately.

Exactly four wheels is a vehicle configuration rule. Counting a spare or a six-wheel truck breaks it. Model wheel positions as children and validate required counts on sign-off. Likewise, a change from apprentice to supervisor should change an assignment. Creating a subtype for every temporary role complicates transfers and overlapping duties. Use separate subtype tables for genuinely different required facts.
