# Worked Example: A Small SaaS Product

This example is illustrative. It is not user research or a claim about a real company.

## Scenario

A small service business uses spreadsheets and chat messages to track incoming customer requests. Staff report that requests are missed and customers cannot easily see progress.

## Phase 01: Discovery

**Initial problem hypothesis:** Staff need a reliable way to track requests from intake to completion.

**Evidence still needed:** Observe current request handling, interview staff and customers, review missed-request records and understand existing tools.

**Do not assume:** That a new dashboard is the right solution.

## Phase 02: Strategy

**Possible outcome:** A request is visible to the right staff member, has a clear status and can be followed through to completion.

**Potential MVP:** Request intake, assignment, status updates and a basic activity history.

**Deferred until validated:** Advanced reporting, automation and complex integrations.

## Phase 03: Research and architecture

Map the request lifecycle. Identify roles such as requester, coordinator and service staff only if they are confirmed in the actual operating context. Test whether users understand status labels and navigation categories.

## Phase 04: Experience design

Design the core task: create a request, review details, assign ownership, update status and confirm completion. Include duplicate requests, missing information, reassignment and failed updates.

## Phase 05: UI design

Prioritize status clarity, readable request details and responsive layouts. Use realistic content and test long names, addresses and notes.

## Phase 06: Design system

Start with the patterns actually repeated in the MVP: buttons, form controls, status indicators, tables or lists, navigation and feedback messages. Avoid building a large system before repeated needs are known.

## Phase 07: Validation

Ask representative users to complete realistic tasks in a prototype. Observe whether they can identify ownership, understand status and recover from missing information.

## Phase 08: Handoff

Document status transitions, permissions, validation, empty states, loading behavior and acceptance criteria. Review implementation with engineering.

## Phase 09: Launch

Verify request creation, assignment, status changes, notifications and event tracking. Prepare support guidance and a mitigation plan.

## Phase 10: Post-launch

Review whether fewer requests are missed, whether staff can locate current status and whether customers need fewer follow-up contacts. Confirm data quality before drawing conclusions.

## Example decision record

**Decision:** Use a clear status label and a timestamp in the request list.

**Rationale:** Users need to understand both the current state and how recently it changed.

**Risk:** A timestamp alone may not explain why a request has not progressed.

**Validation:** Test comprehension with staff and requesters before release.
