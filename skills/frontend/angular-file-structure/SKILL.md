---
name: angular-file-structure
description: Organize, review, or refactor Angular application files and feature boundaries as the codebase grows.
---

# Angular file structure

Inspect the existing architecture, Angular version, project instructions, and affected imports before proposing or moving files. Respect established conventions and the requested scope. Organize by responsibility; do not create empty folders or layers for anticipated needs.

- Keep related code together in feature slices. Place feature-specific UI, routes, data access, and state within the owning feature; subdivide only when useful.
- Keep application-wide infrastructure and cross-cutting capabilities independent of feature implementations. Group them by responsibility, such as authentication or HTTP, rather than collecting unrelated code in a generic services folder.
- Place broadly reusable UI and pure utilities in shared locations only when they are actually shared. Keep feature-specific business logic with its feature.
- Features may use shared UI and application infrastructure. Avoid dependencies from infrastructure or shared UI back into features, and avoid circular dependencies.
- Consider lazy-loaded feature routes where appropriate to the application and existing routing conventions. Do not introduce routes, facades, state libraries, or additional packages solely to match a template.
- Keep component templates, styles, and tests close to their implementation when consistent with project conventions. Choose names that communicate the domain and responsibility.
- During a refactor, preserve behavior and public interfaces, update imports and configuration, and run relevant tests before and after the change. Run the project's required broader checks afterward.

Source: [Angular Best Practice File Structure Principles 2026](https://medium.com/@bolik/angular-best-practice-file-structure-principles-2026-41f1d1383cda).
