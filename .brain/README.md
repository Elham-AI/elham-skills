# Brain Tooling

Use `uv run --no-project --with pyyaml python -X utf8` for the commands below. Clone the required private knowledge vaults into the locations configured by `.brain.json` (or update those paths for your machine). Run `python -X utf8 .brain/scripts/brain_governance.py start . --query <topic>` after the registered brain pull/reconcile step at session start, read matching notes and the applicable skills, then verify claims against source.

Run `python -m unittest discover -s .brain/tests -v` before publishing governance changes. These tests cover the governance scripts and actual brain routing, not application behavior.

Always pull brains before reading and push brains after writing. This helper reads already-synchronized local context; it does not run Git or certify remote freshness. Follow the owning onboarding and sync skill for leases, validation and publication.
