# Launch Preparation

**Decision question:** Is the product safe, understandable, measurable and supportable at release?

## Purpose
Coordinate release readiness across product, design, engineering and operations.

## Inputs
- Implementation and QA status
- Release scope and deployment plan
- Analytics and instrumentation plan
- Support, content, legal, privacy and security input as relevant

## Workflow

1. Confirm the release scope and what is intentionally excluded.
2. Run functional, visual, responsive and accessibility checks appropriate to the risk.
3. Verify analytics events, properties, consent and data quality.
4. Review onboarding, transactional messages, help content and support workflows.
5. Check performance and reliability with engineering.
6. Confirm privacy, security, legal and regulatory reviews where applicable.
7. Prepare known limitations, rollback or mitigation plans and escalation paths.
8. Agree on launch owners, monitoring window and decision authority.
9. Record readiness status and unresolved risks.

## Expected outputs

- Launch readiness checklist
- QA sign-off and known issues
- Analytics validation record
- Support and communication plan
- Release decision record

## Quality gate

- [ ] Release-critical user journeys work end to end.
- [ ] Instrumentation captures agreed events correctly.
- [ ] Known issues have impact, owner and mitigation.
- [ ] Support teams know what is changing.
- [ ] Release authority and rollback criteria are clear.

## Common failure modes

- Treating visual approval as release approval.
- Launching without event validation.
- Leaving support teams unaware.
- Hiding known limitations.

## Handoff

Move to post-launch review with baseline metrics, monitoring owners and a defined review date.

## Working note

Adapt the depth of this phase to the product's risk, complexity and maturity. Do not skip a necessary check merely to preserve a fixed process. If a check is not relevant, record why.
