# Test Plan: Legacy Vault (GP-11, task 1.07)

Course: CS413 Programming Languages, Final Project
Owners: QA (lead), BE | Points: 5 | Priority: Must

## 1. Scope

The whole system: six required components. Test data is fully invented (see `test_data/owner_entries.json`). No real personal data is used anywhere.

## 2. Test data

| File | Content |
|---|---|
| `test_data/owner_entries.json` | Invented owner Ramon Dela Vega, 5 registered people, 20 entries (family, business, health, personal, finance, one letter with release date 2040-05-01) |
| `test_data/policy_maria.txt` | The handout's sample policy for Maria |
| `test_data/access_test_table.csv` | Access test table (asker, entry, expected result) with the 6 handout scenarios plus 9 extras |

Key counts (for expected results): entries mentioning maria = 7; family-tagged = 9; business-tagged = 6; letter = entry 18.

## 3. Test areas

| # | Area | Paradigm | What is tested | Type |
|---|---|---|---|---|
| 1 | Parser | Language design | Lexer tokens; EBNF grammar; at least four statement types parse (`may see existence`, `may read summary`, `release`, `transfer custody`, `default writing mode`); malformed input raises `PolicySyntaxError`; the interpreter compiles policies to Prolog facts | Unit |
| 2 | Access rules | Logic (Prolog) | Deny by default; deny beats allow; existence vs summary vs full read; release dates (day before, exact day, after); frozen policy after the death trigger; custody transfer after 90 days | Unit + table-driven |
| 3 | Entry pipeline | Functional | Normalize, extract names and topics, correct, diff; functions are pure (same input, same output, input not mutated) | Unit |
| 4 | Hash chain | Functional | Entries are append-only; each hash covers the previous hash; altering, deleting or reordering any entry raises `TamperDetected` | Unit + negative |
| 5 | Writing modes | Object-oriented | Verbatim, light fix and review chosen by polymorphism; original entry always kept; default mode comes from policy | Unit |
| 6 | AI answers | Scripting | Answers only from entries the asker may see; cites each entry by date; says so when there is no record; restricted entries never reach the AI | Integration |
| 7 | Error handling | All | `AccessDenied`, `AmbiguousName`, `TamperDetected`, `PolicySyntaxError` are raised as typed exceptions; system falls back to the safe action (deny) | Negative |

## 4. Approach

1. Load `owner_entries.json` and `policy_maria.txt` as fixtures.
2. Run every row of `access_test_table.csv`: set asker and current date, ask the question, compare to the expected result, record Pass/Fail.
3. For area 6, capture the exact context sent to the AI and assert it contains only permitted entries (this is the main privacy check: test the input, not just the answer).
4. For areas 1 and 4, add negative cases (bad syntax, tampered entry) and confirm the safe fallback.
5. Boundary dates always tested in pairs: 2040-04-30 and 2040-05-01.

## 5. Pass criteria

- All "Must" rows in the access test table pass (AT-01 to AT-06).
- No restricted entry ever appears in AI context or output.
- Neutral replies are identical for "no access" and "no such entries" (no information leak).
- Every failure path raises the right typed exception and ends in deny.

## 6. Verification of AI-written code

For any code written with AI help, we verify it by running the tests above, reading the code against the grammar, and checking no test was weakened to make it pass. Record this in the project report.

## 7. Risks and open questions

- A family-tagged entry that also has a release date could leak through the family summary. The current data tags the letter `letter` only; the team should decide the rule and add a test.
- Entry 11 (business, mentions maria) is counted for existence but must never be shown. Confirm this reading of "existence access" with the instructor.
- AT-08 and AT-10 depend on the final policy design.

## 8. Roles

QA (lead): owns the table and runs it. BE: provides fixtures loaders and the AI-context capture hook.

## 9. Checklist (task 1.07 acceptance criteria)

- [x] Plan covers parser, access rules, entry pipeline, hash chain, writing modes, AI answers
- [x] Fictional owner and entries, no real personal data
- [x] Dates and tags (family, business) and one letter with a release date
- [x] Access test table with the six handout scenarios (AT-01 to AT-06)
- [ ] Stored in the repository and linked in Kaneo (to do by you)
