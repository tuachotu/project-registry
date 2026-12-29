# Public portfolio feed

The [index](README.md) lists products for readers. The [generator](scripts/generate-portfolio.py) builds a separate UTF-8 JSON array for the homepage. Run it from the repository root with Python 3.9+ and PyYAML (CI pins 6.0.3). It writes projects.json without credentials or service configuration.

## Published records

- Products appear in filename order from projects/*.md, excluding README.md. Each filename stem must match its unique lowercase slug. The [template](templates/project.md) documents the YAML input. The generator exports name, slug, category, summary, status (active, paused or released), website and app_store (nullable), repositories (GitHub URL array), open_to_collaboration (boolean or null) and last_updated (YYYY-MM-DD string).
- [Shared components](shared-components/README.md) follow in document order. Each linked level-two heading supplies name and a single repository URL. The first nonblank body line supplies summary. Category is shared-engineering-component. Consumers cannot assume these rows have a slug or status. A component URL must be unique across both groups.

## Publication and limits

The [Pages workflow](.github/workflows/publish-portfolio.yml) tests and builds on protected main pushes affecting profiles, the component list, generator or publishing workflow. It checks the published file digest and cross-origin access for the homepage. Editing this specification alone does not publish the feed.

Validation checks URL syntax. Reviewers still verify public visibility and homepage grouping. Profile prose and planned capabilities are outside the feed. A listed repository or lifecycle status does not establish deployment.
