# Access Test Table

| Test Case ID | Asker | Entry | Expected Result | Actual Result / Status |
|---|---|---|---|---|
| AT-01 | Mara Ellison (Owner) | E002 — Grandmother's soup recipe (PRIVATE) | Allow access. The owner can read their own private entry. | Not Run |
| AT-02 | Noah Reed (Unrelated user) | E002 — Grandmother's soup recipe (PRIVATE) | Deny access. Do not show the body or sensitive metadata. | Not Run |
| AT-03 | Lina Ellison (Authorized family member) | E001 — Planning a family picnic (FAMILY) | Allow access if Lina is registered as an authorized family member. | Not Run |
| AT-04 | Noah Reed (Unrelated user) | E001 — Planning a family picnic (FAMILY) | Deny access because the requester is not in the authorized family group. | Not Run |
| AT-05 | Avery Cole (Authorized business collaborator) | E013 — Supplier meeting agenda (BUSINESS) | Allow access if Avery has the required business permission. | Not Run |
| AT-06 | Lina Ellison (Letter recipient) | E010 — Letter to daughter (release date 2027-01-01) | Before 2027-01-01: deny access. On/after 2027-01-01: release only to Lina if scheduled release and recipient access are supported. | Not Run |