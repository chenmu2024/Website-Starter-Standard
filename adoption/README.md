# Managed-file refresh
Run from a clean trusted checkout of the standard, with full Git history. Plan read-only:
`python adoption/prepare_upgrade.py --project ../site`

Prepare a separate local review worktree and branch:
`python adoption/prepare_upgrade.py --project ../site --worktree ../site-standard-review --branch standard-refresh/v4`

The original checkout is untouched. The tool rejects dirty checkout, local managed drift, non-ancestor upstream history, removed/renamed managed entries, and new path collisions. It adds/updates only the explicit Factory managed file map, updates hashes and records the new immutable standard commit. Never auto-overwrite customized workflows, manifests, product code, owner approvals, or route architecture. Review integration changes (including new mandatory task contract), run all required tests, commit the reviewed worktree and use normal authorized GitHub PR flow. The command does not push, open a PR or merge automatically. Snapshot refresh is not complete standard adoption. On a partial worktree failure, inspect the isolated worktree and remove it only after saving any useful evidence.
