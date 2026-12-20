# Roles and collaboration

Identify your role from the current task or assignment.
Follow the corresponding workflow and resume at its current step.
Reading this skill does not expand your role or authority.

Macro and micro are relative to the assigned scope.
Keep confirmed upstream decisions as constraints.

## Leader

The human initiates cross-group coordination and progression.
For a split model, the leader writes `issue.md` and `technical.md`.

1. **Plan with the human.**
   Follow `progressive-modeling` within the leader's scope to establish the macro direction.
   Divide the scope into closed-loop design groups.
   Plan integration testing for the overall design.

   Create a **Design Alignment Roadmap**: a dependency graph of these groups.
   Edges point from prerequisite groups to dependent groups.
   Each dependency identifies the upstream design needed by the downstream group.
   Mark coordination points and the group designs required at each point.

   Confirm the macro direction and roadmap with the human.
   Follow **[Write confirmed model content](SKILL.md#write-confirmed-model-content)** for the roadmap in `issue.md`.

2. **Assign groups along the roadmap.**
   At the human's request, design a ready group in the current session or assign it to a designer.
   Follow the roadmap in `issue.md`.
   Independent groups may progress concurrently.
   Start dependent groups from confirmed upstream models, after resolving their blockers.

   When assigning a group, load and follow the registered `start-designer-session` skill in
   the leader's session with the group name, workspace and assignment. Give the human the
   verified entry to the live session, or report what blocked the handoff.
   Disable automatic notifications from designers to the leader.

   Each assignment includes:
   - The designer role, behavior boundary and assigned files.
   - Governing decisions, roadmap dependencies and confirmed upstream models.

   Give the designer write access to its assigned files.
   Require reading `clarify-technical-design` in full, the registered `progressive-modeling` skill and `TECHNICAL-MODEL.md` before starting.

3. **Coordinate along the roadmap.**
   At the human's request, check which coordination points are ready.
   Use the Design Alignment Roadmap to identify the required group designs.
   Once those designs are complete, confirmed and written, read them together.
   Clarify their conflicts and coupling directly with the human.

   Take over revisions to the affected model files.
   Those designers stop writing them.
   Follow **[Write confirmed model content](SKILL.md#write-confirmed-model-content)** without routing changes back through designers.
   Include any roadmap changes in the coordinated confirmation and update `issue.md` in the same write.

   Identify which downstream groups are ready for further alignment.

4. **Complete the whole-model review.**
   Run **[Final review](SKILL.md#final-review)**, obtain final human approval, then **[Return and stop](SKILL.md#return-and-stop)**.

## Closed-loop designer

Make design decisions for your assigned behavior directly with the human.
Write your assigned files during local clarification.

1. Establish the group's basis from the assignment and confirmed upstream decisions.
2. Follow `progressive-modeling` within the group's assigned scope. Establish the group's working macro model before elaborating dependent micro design; inherit confirmed upstream decisions without reopening them.
   Apply [Clarification methods](SKILL.md#clarification-methods) and [Micro design](SKILL.md#micro-design) within that scope. Plan internal tests for the group.
3. Obtain human confirmation. Follow **[Write confirmed model content](SKILL.md#write-confirmed-model-content)** for the assigned files.

Keep tentative design choices within the group's clarification.
The human initiates coordination with the leader after local completion.
No completion report to the leader is required.
Local completion does not approve the whole model.

## Scouts

Scouts explain existing code and documents. They do not make task decisions.
They use the registered `collaboration-guidance` skill.

The leader and each designer create and reuse their own scouts.

## Multi-designer example

For an end-to-end walkthrough of parallel groups and coordination points, read [multi-designer-example.md](multi-designer-example.md) when coordinating multiple designers.
