-- A: two extra joins
SELECT m.machine_id, m.site, sd.region, j.technician, v.vendor, SUM(p.part_price) AS cost
FROM job j
JOIN machine m   ON m.machine_id = j.machine_id
JOIN site_dim sd ON sd.site = m.site
JOIN job_part jp ON jp.job_id = j.job_id
JOIN part p      ON p.part_no = jp.part_no
JOIN vendor v    ON v.part_no = p.part_no
WHERE j.done_on >= date('2026-03-01')
GROUP BY m.machine_id, m.site, sd.region, j.technician, v.vendor;

-- B: the same facts, one wide table
SELECT machine_id, site, region, technician, vendor, SUM(part_price) AS cost
FROM report_jobpart
WHERE done_on >= date('2026-03-01')
GROUP BY machine_id, site, region, technician, vendor;

