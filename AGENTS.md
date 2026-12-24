# Working agreements

Before editing, read the approved plan and progress log, inspect Git status and the current branch, and switch to a dedicated feature branch. Preserve pending changes. On resumption, repeat these checks and rerun the last validation.

Stay within the approved scope. Update the plan log after each meaningful step. Check relative links and review every changed file for sensitive or unverified details.

Obtain explicit permission before commits, pushes, merges, deployments or external writes. Obtain separate approval immediately before any infrastructure change. Never store credentials or secrets.

This repository is public. Include only verified public facts and links. Keep internal procedures and private repository references out of every file.

## Project profiles

Keep one Markdown profile per project in projects/, named after its lowercase slug. Follow the [template](templates/project.md) and link the profile from the [index](README.md).

Use active, paused or released for current lifecycle states. Record collaboration separately as true, false or null when unknown. Use null for missing scalar values, an empty list for unverified public repositories and a quoted YYYY-MM-DD review date.

Distinguish shipped capabilities from founder plans. Parse the YAML front matter and check that index links, profile names and public URLs agree before committing.

## Public repository Definition of Done

Confirm public visibility before registration. List each product in the index and each product-specific repository under its parent. Register reusable engineering components once in [Shared engineering components](shared-components/README.md) using a linked level-two heading followed by a single-line plain text summary. Run both Python scripts in scripts/ and review projects.json. Verify successful publication and the live homepage link in the correct group before marking registration complete.
