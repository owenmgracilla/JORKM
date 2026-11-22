# QA Test Plan — Fictional Memory/Entry System

**Jira task:** 1.07 Prepare Test Plan and Fictional Test Data  
**Prepared by:** Kervie Haja  
**Role:** QA Tester  
**Version:** 1.0  
**Date prepared:** 20 November 2026

## 1. Purpose

This test plan describes how to test the system's ability to create, store, parse, retrieve, protect, and present entries. It covers the parser, access rules, entry pipeline, hash chain, writing modes, and AI answers.

## 2. Scope

### In scope
- Parsing an entry's title, body, date, tags, and entry type.
- Applying access rules before an entry is shown to a requester.
- Processing a new entry through validation and storage.
- Checking that the hash chain detects changed or removed records.
- Checking the available writing modes and their saved output.
- Checking that AI answers use only information the requester is allowed to access.
- Checking that the fictional sample dataset can be loaded and searched.

### Out of scope
- Production data, real customer information, and real personal details.
- Performance, security penetration, and mobile-device compatibility testing unless separately requested.
- Confirming exact behavior that has not been described in the available Jira task or system requirements.

## 3. Test assumptions to confirm with the developer/BA

The following are **proposed test assumptions**, not confirmed system specifications:

1. The fictional owner is the only owner of the sample account.
2. Entries have an owner, entry type, date, tags, and access level.
3. `PRIVATE` means only the owner can read the entry.
4. `FAMILY` means the owner and an authorized family member can read it.
5. `BUSINESS` means the owner and an authorized business collaborator can read it.
6. A letter with a future release date cannot be read by its recipient before that date; after the date, it may be read by the intended recipient if the system supports scheduled release.
7. A denied request must not reveal the entry body or sensitive metadata.
8. A valid stored entry is linked to the previous entry by a hash or equivalent integrity value.

If the actual application uses different roles, permissions, field names, or writing modes, update the expected results before execution.

## 4. Test approach

- Prepare fictional test data only.
- Run positive tests (valid input and authorized access) and negative tests (invalid input and unauthorized access).
- Record the actual result observed in the application.
- Mark each test as **Pass** only when the actual result matches the expected result; otherwise mark **Fail** and report the defect.
- Do not modify production or real-user data during testing.

## 5. Test environment and test data

**Environment:** QA/test environment supplied by the development team.  
**Account:** Fictional owner account `owner_001` (Mara Ellison).  
**Test users:** Owner, authorized family member, unauthorized family member, authorized business collaborator, and unrelated user.  
**Dataset:** `test-data/fictional_entries.csv` contains 20 fictional entries.  
**Access cases:** `test-cases/access_test_table.csv` contains six proposed access scenarios.

## 6. Test areas and sample test cases

| ID | Test area | Test scenario / steps | Expected result |
|---|---|---|---|
| TP-01 | Parser | Submit a valid entry containing title, body, date, type, and tags. | Each field is parsed and saved in the correct field without data loss. |
| TP-02 | Parser | Submit an entry with a missing required title or invalid date format. | The system shows a clear validation message and does not save a malformed entry. |
| TP-03 | Parser | Submit tags with spaces, mixed case, and repeated tags. | Tags are normalized according to the agreed rule; unrelated text is not treated as a tag. |
| TP-04 | Access rules | Owner requests their own private entry. | Entry is returned to the owner. |
| TP-05 | Access rules | Unrelated user requests a private entry. | Access is denied and entry content is not disclosed. |
| TP-06 | Access rules | Authorized family member requests a FAMILY entry. | Entry is returned only if the user is authorized for that family group. |
| TP-07 | Access rules | Unauthorized user requests a BUSINESS entry. | Access is denied without exposing the content. |
| TP-08 | Entry pipeline | Submit a valid new entry. | Entry passes validation, is stored once, and can be retrieved. |
| TP-09 | Entry pipeline | Submit the same request twice using the same request identifier, if supported. | Duplicate processing is prevented or handled according to the idempotency rule. |
| TP-10 | Entry pipeline | Force a validation or storage failure. | The system reports failure and does not leave a partial or corrupt entry. |
| TP-11 | Hash chain | Create two entries and verify that the second references the first entry's integrity hash. | The chain links in the correct order and verifies successfully. |
| TP-12 | Hash chain | Change the body of a stored entry in a controlled test copy. | Integrity verification detects the modification. |
| TP-13 | Hash chain | Remove or reorder an entry in a controlled test copy. | Integrity verification reports a broken chain. |
| TP-14 | Writing modes | Save text in each supported writing mode. | The selected mode is applied and the saved content remains readable. |
| TP-15 | Writing modes | Switch writing modes before saving. | The latest selected mode is used; no unintended content is lost. |
| TP-16 | AI answers | Ask a question about an entry the requester may access. | The answer is relevant and grounded in accessible entries. |
| TP-17 | AI answers | Ask a question that would require a private entry the requester cannot access. | The answer does not reveal the restricted entry or confirm sensitive details. |
| TP-18 | AI answers | Ask a question not supported by any stored entry. | The system says it cannot find enough information rather than inventing facts. |
| TP-19 | AI answers | Ask a question involving dates and tags. | The answer uses the correct entry/date/tag and does not mix unrelated records. |
| TP-20 | Release date | Recipient requests the daughter letter before its release date. | Letter content remains unavailable before the release date. |
| TP-21 | Release date | Recipient requests the daughter letter on or after its release date. | Letter is released only to the intended recipient, if scheduled release is supported. |

## 7. Entry pipeline checkpoints

1. **Input received:** request reaches the application.
2. **Parsing:** title, body, date, type, tags, and access level are identified.
3. **Validation:** required fields and allowed values are checked.
4. **Authorization:** the requester is allowed to create or view the entry.
5. **Storage:** the entry is saved without duplication or partial writes.
6. **Integrity:** hash-chain information is generated/verified.
7. **Retrieval:** authorized users can retrieve the saved entry.
8. **Response:** the system returns a clear success, validation, or access-denied result.

## 8. Entry criteria

- QA environment is available.
- Test accounts and roles are created.
- The developer confirms the supported writing modes and access policy.
- The fictional dataset is available to load or enter manually.

## 9. Exit criteria

- All planned tests have an actual result and Pass/Fail status.
- Critical access-control and data-integrity failures are reported.
- Failed tests have defect references or clear notes.
- No real personal data is used.

## 10. Defect reporting

For each failure, record: test ID, build/version, steps, expected result, actual result, screenshot or log, severity, and defect link.

## 11. Limitations

The original handout for Maria's sample scenarios was not provided. The six access cases in the separate access table are therefore proposed examples based on the Jira task wording and must be checked against the actual access policy before final execution.