# One row represents one part used on one job

Under the exercise assumptions, (job_id, part_no) identifies a line, job_id determines machine_id, technician and done_on, machine_id determines current site, and part_no determines current catalogue price. The technician is assigned to the job. A suggestion that machine_id determines technician fits the five lines but fails in the generator, where a machine repeats every 50 jobs and technicians cycle every seven. A historical sale price would need to live on the line or in a price history table.

```mermaid
erDiagram
 FLAT_JOBPART {
  int job_id PK
  string part_no PK
  string machine_id
  string site
  string technician
  string part_price
  date done_on
 }
```

```mermaid
erDiagram
 MACHINE ||--o{ JOB : hosts
 JOB ||--o{ JOB_PART : consumes
 PART ||--o{ JOB_PART : identifies
```

Atomic values give 1NF. Moving job and part facts off the composite key removes partial dependencies for 2NF. Moving site out of job removes a transitive dependency for 3NF. The two column key disallows two separate uses of the same part on one job. Add quantity if needed.

[Five-line test](anomalies.py) · [Results](anomalies.txt). Moving cnc-01 touches three lines. Two independent edits could leave sites inconsistent if they choose different subsets. The unused part needs a null job in the flat design. Deleting jobs 1 and 2 erases the last price for P-0001. In the new model each change has a single home.

## Questions worth checking

- [CROSS JOIN](https://www.sqlite.org/lang_select.html) multiplies 20,000 jobs by ten parts. k runs from 1 to 10, so modulo 40 still yields only ten part numbers.
- [printf](https://www.sqlite.org/printf.html) yields display text. CAST restores arithmetic for this fixture. Use integer cents in production.
- [dbstat](https://www.sqlite.org/dbstat.html) counts pages per object. The quoted sizes exclude indexes. DISTINCT cannot reconcile two prices for one key. A conflicting pair would fail the part primary key.
