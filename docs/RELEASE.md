# Public preview 0.1 release notes

This is the first source-filtered distribution. Its version is independent of the internal research versions. No account credentials or application installation are needed for the data, browser build or unit tests.

## Included

- Four bundles containing 471 source and condition records, including 24 estimated wood tensors.
- A separate 45-row experimental modulus table with author and modification credits.
- An offline browser generator and two solver adapters.
- An integration roadmap, schema, tests and a read-only GitHub Actions workflow.

## Packaging

The source archive contains only the repository files. A separate convenience archive may also include the generated build/ directory. A checkout can recreate the browser and input scripts with Python. SolidCraft CLI is required to regenerate its native catalog revisions.

Keep the root notices, licenses, source data and documentation in either archive. Keep the companion credits with the experimental observations. Generated files may omit fields that exist in their source records. Read the source before making engineering decisions.

## Maintainer checks

1. Check every new input against the upstream license and any separate third-party notices. Record the pinned revision or DOI, author, transformations and exceptions. Hold unresolved material outside the release.
2. Run the tests and build from a clean checkout. Validate the four bundles against the JSON Schema. Review record counts, IDs, units, elastic reciprocity and omitted fields.
3. For a binary-free catalog release, run both CLI checks described in the README and record their versions. Inspect for unexpected absolute paths or computer-specific provenance.
4. Review the exact staged file list. Exclude local research folders, PDFs, caches, personal contacts, credentials and solver binaries. Check links after packaging.
5. Confirm the repository owner, intended visibility and release tag before publishing. Report the scope of each check. Local execution does not constitute a hosted CI run or solver validation.
