# Design System

**Decision question:** How will the product stay consistent while remaining easy to change?

## Purpose
Create shared foundations and components that improve quality and delivery efficiency.

## Inputs
- Visual direction and representative screens
- Existing component library and codebase
- Engineering conventions and platform constraints
- Product roadmap and team capacity

## Workflow

1. Audit current UI patterns and identify duplication or inconsistency.
2. Define design principles and system scope.
3. Create design tokens for color, type, spacing, radius, elevation and motion where needed.
4. Define component anatomy, variants, states and usage guidance.
5. Document accessibility behavior and content rules for components.
6. Align design components with engineering implementation.
7. Set naming, ownership, versioning and contribution rules.
8. Publish examples and guidance for correct and incorrect use.
9. Plan migration and measure adoption.

## Expected outputs

- Token set
- Component library
- Usage documentation
- Design-to-code mapping
- Governance and contribution model

## Quality gate

- [ ] Components solve repeated needs and are not abstracted prematurely.
- [ ] Variants and states are documented.
- [ ] Design and code implementations are aligned.
- [ ] Accessibility behavior is included.
- [ ] Ownership and change process are clear.

## Common failure modes

- Building a large library before patterns stabilize.
- Creating variants for every one-off case.
- Allowing design and code libraries to drift.
- Treating documentation as optional.

## Handoff

Move to validation with stable components and enough system coverage for the tested scope.

## Working note

Adapt the depth of this phase to the product's risk, complexity and maturity. Do not skip a necessary check merely to preserve a fixed process. If a check is not relevant, record why.
