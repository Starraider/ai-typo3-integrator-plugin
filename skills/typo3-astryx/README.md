# typo3-astryx

Use this skill for TYPO3 projects that install or develop the Astryx extension: installation and configuration, Content Block and Fluid component changes, StyleX tokens and recipes, built-in themes, and consuming-site overrides. It helps identify the correct package owner and follows the installed package's manuals, source, and build contract.

## What this skill solves

Astryx has extension-specific configuration, rendering, themes, and StyleX build contracts. TYPO3 projects vary in how Composer packages are laid out, which runtime/container they use, and what their sitepackages are named. This skill discovers those boundaries rather than assuming a particular repository layout or product package name.

## Use when

- Installing or configuring `skom/typo3-astryx` in a TYPO3 project.
- Extending Astryx Content Blocks, Fluid components, Site Settings, page theme fields, or rendering.
- Adding or changing StyleX token families, component recipes, consumer overrides, or Astryx themes.
- Explaining where Astryx design values and styles live or how generated styles reach TYPO3.

Use the companion `typo3-stylex` skill for generic StyleX Connector and Vite installation or repair. For combined tasks, use this skill for Astryx-specific source decisions and `typo3-stylex` for the generic pipeline.

## Expected outputs

A source-backed extension or consuming-site change, a clear installation/configuration result, or a response that routes work to its authoritative source. Style changes identify the token/recipe source, owning package, rendering entrypoint, generated output, and relevant verification.

## Context requirements

Identify the actual Composer project root, Astryx package/source root, and consuming sitepackage or application package from the target project's manifests, installed packages, TYPO3 configuration, and build setup. These paths and package names can differ between projects; a project may also have multiple consumer packages. Read applicable repository instructions and the installed Astryx version's Installation, Configuration, and Styling manuals when available. Use project-specific design-system guidance if present, but do not require it.

## Installation

This skill can live in a repository skill directory such as `.agents/skills/typo3-astryx/` or in a user's skill directory. To share it with another project, add the skill directory to that repository's configured skills location or install it in the agent's user skills directory. Keep the companion `typo3-stylex` skill available for generic connector and Vite tasks. Do not bake a particular Composer project path or sitepackage name into this skill.

## Example prompts

- “Install Astryx in this TYPO3 project and configure its Site Set and packaged assets. Check this release's requirements first.”
- “Add a semantic warning color token and use it for a new notice state. Keep controlled component styling in StyleX and explain the required build steps.”
- “Add a supported theme to Astryx, including its token bridge, TYPO3 setting, and documentation. Keep theme identity and light/dark mode separate.”
- “Our site needs its own card treatment. Discover which package owns that styling and update it using the existing StyleX contracts.”

## Validation

For skill structure, run the Agent Skills validator and `skills-ref validate` against the skill directory. For an Astryx implementation, follow the relevant checks documented by the installed package and target project; a successful package build alone does not establish visual rendering correctness.

## Related skills

- `typo3-stylex` for the generic StyleX Connector/Vite pipeline.
- TYPO3 Content Blocks workflows for schema, template, and preview work that accompanies a block styling change.
- TYPO3 DDEV/Vite workflows when the target project uses DDEV and needs base Vite integration outside Astryx.

## License

CC BY 4.0, as declared in this skill's frontmatter: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
