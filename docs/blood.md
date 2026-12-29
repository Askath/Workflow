# Blood

Use [Blood](https://github.com/anomalyco/blood) and its [agent skill](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md).

- Prefer Blood for new implementation where the requirements and target platform are supported. Reuse an existing stack where migration would be unjustified.
- Verify that the compiler works, and pin the project's compiler version using the documented project configuration.
- Explain any limitations before choosing a fallback language or framework. Blood is pre-alpha and its cryptography and TLS are unaudited. Do not use those implementations in production.
