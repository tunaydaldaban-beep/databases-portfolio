

-- Run the two updates one at a time so each gets its own Run Time line.
-- Change one machine's site. In 3NF that is one row; in the report table it is
-- every row for that machine (4,000 here).
UPDATE machine        SET site = 'Bielefeld' WHERE machine_id = 'cnc-02';
UPDATE report_jobpart SET site = 'Bielefeld' WHERE machine_id = 'cnc-02';

-- Storage (dbstat: pages per object)
SELECT 'normalized (job + job_part + part + machine)' AS design,
       (SELECT SUM(pgsize) FROM dbstat WHERE name IN ('job','job_part','part','machine')) AS bytes;
SELECT 'denormalized (report_jobpart)' AS design,
       (SELECT SUM(pgsize) FROM dbstat WHERE name = 'report_jobpart') AS bytes;

