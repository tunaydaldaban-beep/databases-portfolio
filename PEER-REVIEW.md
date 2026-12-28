# Peer feedback and follow-up

## [Isa Babayev’s review of Module 1](https://github.com/tunaydaldaban-beep/databases-portfolio/issues/1#issuecomment-6303546021)

Isa highlighted the independent Python check, the query plan and the boundary at 18:00. He reviewed the documented results without rerunning the full dataset.

**Response.** Thanks, Isa. Your point about the boundary matters because a reading at 18:00 belongs outside the evening sample. The [dashboard export](Module01/dashboard.csv) now gives us three machine averages to compare with the [Python results](module-01/query-results.md).

## [Isa Babayev’s review of Module 2](https://github.com/tunaydaldaban-beep/databases-portfolio/issues/2#issuecomment-6329880910)

Isa singled out the duplicate part, the missing machine reference and the distinction between what a diagram shows and what the database enforces. He also checked the results of the 25 contract tests.

**Response.** Thanks for checking the contract, Isa. The [round trip](Module02/mermaid-lab.md) gave a concrete example of the distinction you mentioned. All four foreign keys survived, but the reconstructed schema accepted a negative price. A relationship diagram alone would have missed that regression.

## Comparing the later work

The [Module 3 comparison](Module03/comparison.md) uses two public benchmark reports. The tests differ in version and sampling method. Both show why an index can improve one lookup while slowing a broad report.

Two questions for a future review

- If a vibration sample is corrected upward, should the new value create an alarm? The current rule fires on insertion.
- In July at Newark, should 28 missing records change the staffing recommendation? Even if none were late and all 29 unknowns in the 15:00 group were late, that hour would reach 352 delayed flights, below 368.
