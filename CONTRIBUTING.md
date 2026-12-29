# Contributing to OEML

Questions, reproducible counterexamples, corrections and small adapters are welcome. Search existing IDs before adding a condition.

1. Open an issue describing the material, use case, affected ID and evidence. A citation alone is welcome as a research lead. Keep private files and licensed standards out of issues.
2. For data, include an explicit reuse basis, author, source link, table or specimen locator, units, axis conventions, condition, sample count if known and a short description of changes. Include applicable notices. Public download access alone does not establish reuse rights.
3. Preserve missing fields. Distinguish a minimum from a mean, an estimate from a measurement and material failure from specimen peak load. Avoid converting hardness to strength without a separately documented model.
4. For a new source, use a separate bundle, update the schema and source list, add attribution in NOTICE.md and test the adapter. Keep the existing ID for corrections. Do not copy solver executables, account exports, third-party illustrations or unrelated personal details.
5. Run `python -m unittest discover -s tests -v` and `python tools/build.py`. Check the generated output locally. Submit the source changes only. Explain any numerical changes and list the tests run.

By submitting original code or project documentation you agree to its distribution under MIT. Data contributions must specify their own compatible redistribution terms. Only contribute material you have the right to supply. Declare third-party sources and substantial AI assistance. Maintainers may defer data pending evidence.

For a rights concern, identify the affected file and source and describe the requested correction or removal. Use a private reporting channel for sensitive information if the repository provides one.
