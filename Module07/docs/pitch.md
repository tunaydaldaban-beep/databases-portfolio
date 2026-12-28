# Ten-minute demonstration and five minutes of questions

**0–1 min · Set the scene.** Maya has one extra agent for one hour at Newark. At 20:00 more than half the flights with recorded delays left late. At 17:00 fewer than half did. Which hour would you cover? Give the audience a moment to choose before showing the totals.

**1–3 min · Newark.** Open ShiftScope.html. Start at EWR, July, 100. Point to the 17:00 hour and read 368 late flights, then 745 known and 28 unknown. Compare that with 309 delayed at 20:00. The lower percentage at 17:00 still represents 59 more delayed flights. If each disrupted flight brings people to the desk, cover 17:00 first.

**3–5 min · Kennedy.** Change only the airport to JFK. The lead shifts to 19:00 with 378 of 725 known departures late. A uniform citywide shift would miss that difference.

**5–7 min · Missing evidence.** Select EWR, January, 1,000. The dashboard asks for a lower threshold. Show how Export CSV becomes available when eligible hours return. Return to 100. Explain why a missing delay never counts as punctual and why a month is aggregated by scheduled local hour.

**7–10 min · Design.** Open slides.html. Explain the FK, source version, generated flag and equality prefix of the index. Show docs/run.txt and the unchanged second import. Use the final slide to explain the scope and limitations of this independent prototype.

## Questions to rehearse

- **Why count flights?** Each disruption is a possible assistance event. Passenger counts and observed queues would be better measures.
- **Why a local file?** One analyst and one fixed snapshot need no shared writer. A live deployment needs a different operations plan.
- **What if the source changes order?** Start a fresh version. Row position is valid only within this extract.
- **Why keep the final sort?** The ranking depends on sums calculated during the query.
- **How do you know the interface works?** Compare displayed numbers with the raw recount. Change airport, month and threshold and exercise the empty state.
- **Could missing data reverse the top two hours?** Even if every unknown in each competing hour was late, the largest possible total would be 352 at 15:00. The 17:00 hour already has 368 confirmed delays.
