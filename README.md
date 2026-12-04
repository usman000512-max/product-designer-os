# Product Designer OS

**From UI/UX Designer to Fully Launched Product Designer**

Product Designer OS is a practical, human-first operating system for experienced designers who want to own the product journey from discovery through launch and continuous improvement.

It is both:
- A **human playbook** for product designers, design leads and cross-functional teams.
- A **tool-compatible skill** that an AI assistant can follow when a team explicitly chooses to use one.

The method does not depend on AI. Research, judgment, design decisions, validation and accountability remain human responsibilities. Tools may support the work, but they do not replace evidence or ownership.

## Who this is for

Working UI/UX designers who already understand interface design and want to strengthen product thinking, strategy, research, delivery, launch readiness and post-launch decision-making.

## The operating model

1. Discover the problem.
2. Set product direction.
3. Understand users and structure the experience.
4. Design the interaction.
5. Create the visual system.
6. Build and govern the design system.
7. Prototype, critique and validate.
8. Partner with engineering and assure quality.
9. Prepare and support launch.
10. Measure, learn and improve.

Each phase includes purpose, inputs, a practical workflow, outputs, quality checks, common failure modes and a handoff to the next phase.

## Quick start

1. Read [`principles/working-agreements.md`](principles/working-agreements.md).
2. Open [`workflows/README.md`](workflows/README.md) and choose the phase that matches your project.
3. Use the matching template from [`templates/`](templates/).
4. Keep decisions and evidence in the project workspace.
5. Do not mark a phase complete until its exit criteria are met.

For a complete project, start at Phase 01. For an existing product, assess the current state first and enter at the earliest phase with a meaningful evidence gap.

## Repository map

See [`FILE-INDEX.md`](FILE-INDEX.md) for the complete list of files.

```text
product-designer-os/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── RELEASE_NOTES.md
├── CONTRIBUTING.md
├── principles/
├── workflows/
├── templates/
├── checklists/
└── examples/
```

## Validate documentation

Run the repository's dependency-free documentation checks locally:

```bash
python scripts/validate_docs.py
```

The same checks run automatically on pushes and pull requests targeting `main` through GitHub Actions. They verify the file index, local Markdown links, Markdown table column counts, `SKILL.md` frontmatter and the ten workflow phase files.

## Version 1.0.0

The initial stable community edition includes the ten-phase method, principles, workflow guides, reusable templates, quality checklists and an illustrative SaaS example.

Read the [Version 1.0.0 release notes](RELEASE_NOTES.md) for the release scope and getting-started guidance.

## What this is not

- A guarantee that a product will succeed.
- A substitute for domain expertise, legal review, security review or engineering judgment.
- A rigid waterfall process. Revisit earlier decisions when evidence changes.
- A UI kit or a collection of attractive screens.
- An AI-only workflow.

## Editions and licensing

The repository is structured so a maintainer can publish a community edition and distribute additional proprietary materials separately. The included MIT license applies to this repository's community edition only. Do not place paid-only material in this repository without replacing or clearly separating its license.

## Working principle

**A deliverable is not complete because a file exists. It is complete when the intended people can use it, the relevant decisions are understood, and the evidence is strong enough for the next step.**
