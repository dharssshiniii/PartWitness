# PartWitness walkthrough

## Thirty seconds
Help a stores planner explain why jobs are waiting even when alternative parts are allowed. Covered 3 of 4 jobs versus 2 with first fit. Door and Panel share just one C. Adding either C or D raises coverage to four. One local HTTP request took 695 ms including client startup.

## One minute
Each unit is a separate vertex. For each job, assign searches compatible units. If one is occupied, try to move its owner before taking the slot. A seen set prevents loops. An unmatched job starts a search through compatible units and their owners. Every reachable unit must be occupied or we could increase coverage. Every reachable owner needs one such unit, plus the waiting jobs. This proves the deficit. Simulate one extra unit of each reachable code.

## Three-minute demonstration
Spend 45 seconds reading the sample aloud and predicting the baseline. Run it and trace the algorithm above for one minute. Add D to stock and verify the wait disappears. Use the remaining time to retrieve the saved JSON and explain one failure case.

## Code map and learning plan
1. Reproduce the example by hand. Read core.py and implement analyze on paper. match wraps the recursive assign search. For J jobs, U units and K candidate codes, repeated matching costs O((K+1)J²(U+1)) with bounded options. Working space O(J+U).
2. Trace main.py from home to page. display recursively renders report dictionaries. submit handles form errors. RequestData validates API input. run computes and inserts a snapshot. history selects by primary key. database opens a connection, creates the table if missing and commits. Move schema.sql to migrations for restricted runtime access.
3. Read test_app.py, break one assumption and write a regression test. Compare greedy and exhaustive assignment. Review Dockerfile and requirements.txt before reproducing the deployment.
4. Implement a change independently. Show which unit moved during reassignment.

## Resume material
- Built PartWitness using Python, FastAPI and MySQL for spare parts allocation.
- Covered 3 of 4 jobs versus 2 with first fit.
- Verified five automated tests including database persistence and error handling.

For KAAR demonstrate SQL persistence. For OASES demonstrate stock substitutions. For Artizent SE trace validation. For Artizent AI discuss why matching needs no model. For HashedIn explain regression testing and deployment boundaries.

## Practice
1. **Who uses this?** Parts planners
2. **What is the unit of work?** One submitted snapshot.
3. **Why FastAPI?** Typed requests and interactive API documentation.
4. **Why MySQL?** Durable retrieval across processes.
5. **Why JSON?** Preserve nested reports without many child tables.
6. **When normalize?** When querying across jobs or tickets.
7. **Why a UUID?** Avoid sequential public identifiers.
8. **Is that authentication?** No. Links confer read access.
9. **Why parameter binding?** Keep values separate from SQL.
10. **Why commit?** Persist the insertion.
11. **What if storage fails?** Return 503 without claiming a saved run.
12. **What if the ID is unknown?** 404 for a valid but absent UUID.
13. **What is 422?** The input fails validation.
14. **How is HTML protected?** Escape dynamic strings.
15. **What prevents huge workloads?** 2000 characters plus domain limits.
16. **Can requests repeat?** Yes. Each success creates another snapshot.
17. **How to deduplicate?** Add a unique client idempotency key.
18. **What does the form call?** submit reuses run inside the process.
19. **What do tests persist?** Synthetic reports in the configured database.
20. **Why no JavaScript app?** Server rendering handles the entire workflow.
21. **Why not first fit?** It can consume a scarce unit too early.
22. **What is an augmenting path?** Reassignments ending at a free unit.
23. **Why is maximum guaranteed?** No remaining augmenting path after processing all jobs.
24. **Can assignments differ?** Yes. Several maximum matchings may exist.
25. **Why count duplicate stock?** Each position is a physical unit.
26. **What if stock is empty?** All jobs wait.
27. **Why track seen units?** Avoid revisiting cycles during one search.
28. **What is the witness?** Jobs whose combined options contain too few units.
29. **How was optimality tested?** 135 small instances against exhaustive enumeration.
30. **Is this procurement advice?** No. It ignores price and certification.
