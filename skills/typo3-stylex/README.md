# typo3-stylex

Use this skill to install, configure or repair the StyleX Connector/Vite pipeline in a Composer TYPO3 project. It covers Vite AssetCollector, manifest output, Fluid key lookup, integration with CSS frameworks, and token/recipe authoring conventions.

## What this skill solves

StyleX compilation, CSS delivery and server-rendered Fluid class lookup cross several build and TYPO3 integration points. This skill identifies the live entrypoint and asset owner, wires the existing pipeline, and verifies that the compiled CSS and connector manifest remain in sync.

## Use when

- Installing or repairing skom/stylex-connector with Vite in a DDEV TYPO3 project.
- Debugging a missing StyleX manifest key, virtual CSS, or duplicated asset include.
- Integrating StyleX with Fluid Styled Content, Bootstrap Package, standalone Bootstrap, or Content Blocks.
- Applying generic semantic token and recipe conventions in a non-Astryx TYPO3 project.

For Astryx extension structure, token family paths, built-in themes, block ownership, or sitepackage changes use [typo3-astryx](../typo3-astryx/README.md). For a combined task, let typo3-astryx own Astryx source decisions and use this skill for generic Connector/Vite wiring.

## Expected outputs

A working development integration, a production build with the Vite and StyleX manifests aligned, and a rendered Fluid element whose generated CSS loads through the selected asset path. For authoring requests, the output also keeps token, recipe and manifest keys aligned.

## Context requirements

The skill needs the consuming TYPO3 Composer root, working or installable DDEV project, actual sitepackage and rendered layout, installed connector version, and current connector setup/integration manuals. It preserves the project's existing Vite/package-manager choices.

## Installation

This project skill lives at `.agents/skills/typo3-stylex/`. Codex discovers repository skills under `.agents/skills/` from the launch directory through the repository root; use the project copy here for this workspace. For another project, copy this directory to its repository `.agents/skills/typo3-stylex/`. A global Codex copy can live at `~/.agents/skills/typo3-stylex/`, but this skill is intended for project-specific TYPO3 work.

## Example prompts

- “Install StyleX Connector with Vite in this TYPO3 14 DDEV site and verify development and production CSS delivery.”
- “Our Bootstrap Package site uses Vite already. Add a StyleX button without duplicating CSS or breaking Bootstrap.”
- “Add semantic spacing and color tokens plus a responsive card recipe in this TYPO3 site; explain the manifest and template keys.”
- “The Astryx extension needs a new built-in theme and ThemeResolver option. Use the project-specific workflow.”

## Validation

Use the current connector documentation for version-specific setup. Validate the SKILL.md with the bundled new-skill validator and `skills-ref validate`. For a project integration, verify both manifests, emitted files, rendered development class/CSS and production asset delivery; a successful compile alone is not sufficient.

## Related skills

- [typo3-astryx](../typo3-astryx/README.md) for the Astryx-specific extension and design-system contract.
- [typo3-ddev-vite](../typo3-ddev-vite/README.md) for base Vite AssetCollector setup in DDEV.
- [typo3-sitepackage](../typo3-sitepackage/README.md) for sitepackage structure and Site Sets.
- [typo3-content-blocks](../typo3-content-blocks/README.md) for block schemas and templates.

## License

CC BY 4.0, as declared in this skill’s frontmatter: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
