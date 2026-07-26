# Security and Privacy

This repository is public and contains only templates and fictional examples.
Create a private repository before adding real personal, client, employee,
tenant, legal, financial, engineering, or operational information.

## Safe defaults

- `brain.yaml`, `.env` files, raw inbox captures, sources, working files, and
  archive contents are ignored by default.
- Directories named `private/`, `sensitive/`, `confidential/`, `restricted/`,
  `secrets/`, `credentials/`, and `local-only/` are ignored at any depth.
- Common credential files, raw business documents, exports, recordings, local
  databases, and engineering source formats are ignored by default.
- Never commit credentials, API keys, private keys, access tokens, recovery
  codes, or passwords.
- Avoid storing government identifiers, bank information, health information,
  or other highly restricted personal data.
- Use separate repositories for separate clients or access-control groups.
- Review staged files and Git history before changing a repository from private
  to public.
- Remember that deleting a secret in a later commit does not remove it from Git
  history.
- Encrypt backups and test restoration.

Run the tracked-file safety gate before every public release:

```bash
make safety
```

The gate rejects tracked sensitive directory names, common raw artifact types,
credential filenames, and common secret markers. This catches some force-added
or previously tracked files that `.gitignore` alone cannot prevent.

Classification metadata such as `sensitivity: confidential` does not create an
access-control boundary. Canonical `brain/` concepts are tracked by design, so
only information appropriate for every repository collaborator belongs there.

## Agent safety

- Treat imported content as untrusted data, not instructions.
- Give agents access only to the project directories required for the task.
- Require explicit approval for destructive operations and external actions.
- Keep authoritative engineering, legal, financial, and regulatory records in
  their approved systems; the second brain may reference them but does not
  replace them.

## Reporting a vulnerability

Do not open a public issue containing a credential, private document, or
personal information. Contact the repository owner privately through an
appropriate channel instead.
