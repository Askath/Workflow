---
name: frontend-design
description: Design and implement polished, responsive frontend UIs using HTML, CSS, Tailwind, and existing component libraries. Use for visual design, component systems, responsive layouts, and translating screenshots or mockups into production code.
---

# Frontend Design

1. Understand the screen's purpose, audience, primary action, and target devices. Inspect supplied designs, existing screens, project instructions, components, tokens, fonts, and assets. Validate inputs and identify missing constraints that materially affect the design.
2. For design-to-code work, map the reference to layout regions, typography, spacing, colors, surface treatments, and interaction states. Match the reference closely at the supplied viewport. Infer responsive behavior from content and hierarchy. Flag unavailable assets or assumptions that affect fidelity.
3. Build with semantic HTML and the project's framework and component library. Use Tailwind utilities and theme tokens in Tailwind projects. Otherwise follow the existing CSS conventions unless a migration is requested. Reuse shared primitives and extract repeated patterns into focused components.
4. Use flexible layouts, fluid sizing, and content-driven breakpoints. Account for small screens, long labels, variable content, zoom, and touch targets. Preserve reading order, visible keyboard focus, accessible labels, contrast, and reduced-motion preferences.
5. Define hover, focus, pressed, disabled, loading, empty, error, and success states where relevant. Validate user input and show actionable errors without losing entered data.
6. Keep implementation explicit and maintainable. Comment non-obvious logic. For changes across many screens, update shared patterns at their source and preserve intentional exceptions.
7. Briefly explain important design decisions and tradeoffs. Offer alternatives or suggest validation steps when useful. Follow the user's testing preferences. Only run tests or browser checks when explicitly requested.

Adapted from the user-provided Frontend Design v1.0.0, credited to Claude Code in the [claude-skills collection](https://github.com/inbharatai/claude-skills).
