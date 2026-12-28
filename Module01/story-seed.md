# Which machine should Lea inspect first?

Lea Winter has one evening inspection slot at Kortmann. Which CNC machine has the most vibration readings above 2.0 mm/s after 18:00? The [seeded telemetry generator](../module-01/generate_telemetry.py) samples each machine every three seconds for two days. An equal sampling interval makes the counts comparable. This is a small industrial engineering problem with a real trade-off. Spending the slot on one machine means leaving the other two running until the next inspection.

## First query

The [analysis script](../module-01/analyze.py) binds `18:00:00` and `2.0` to the two parameters. This question concerns the evening up to midnight.

```sql
SELECT machine, COUNT(*) AS high_readings
FROM readings
WHERE time(ts) > ? AND vib_rms > ?
GROUP BY machine
ORDER BY high_readings DESC, machine;
```

**Inspect cnc-02 first.** The SQL query and a separate pass over the CSV both counted 3,201 high readings on cnc-02, four on cnc-01 and three on cnc-03. A single vibration episode can produce many consecutive readings, so these numbers cannot tell Lea how many separate faults occurred.

The [project shortlist](../Module06b/project-ticket.md) applies the same question about limited capacity to a departure desk. That became [ShiftScope](../Module07/README.md).
