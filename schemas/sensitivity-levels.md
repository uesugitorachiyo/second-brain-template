# Sensitivity Levels

The `sensitivity` extension provides handling guidance. It is not access
control. Repository, filesystem, and document-system permissions remain the
real security boundary.

| Level | Examples | Handling |
| --- | --- | --- |
| `public` | Approved public facts and published material | May be shared |
| `internal` | Normal private operating context | Keep inside the approved team |
| `confidential` | Client, employee, financial, or commercial information | Restrict by need-to-know |
| `restricted` | Credentials, regulated identifiers, highly sensitive records | Do not store in this repository |

When concepts with different classifications are combined, use the most
restrictive applicable level.

Do not infer permission to disclose information from the model's ability to
read it.
