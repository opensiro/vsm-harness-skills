# Local autonomy states

**Methodology version:** 0.3.9

Methodology `0.3.x` adds a parent-governed mode modifier for S3, S4, and S5. This is a classification/publication procedure layered on unchanged VSM Harness Profile semantics.

These symbols are publication notation for autonomous AI agent harness assessments. They are not Stafford Beer concepts and do not attempt to enumerate every ownership arrangement possible in a real organization.

| State | Meaning |
| --- | --- |
| `A` | The VSM function is established and its **decisive organizational decision/feedback loop is closed by an autonomous agent** through a first-party standard-distribution mode. Deterministic runtime machinery may transport or enforce the agent's decision without changing ownership. |
| `A(P)` | The `A` condition is established **and** the same function has a distinct first-party parent-governed mode that is operationally closed. The two modes need not be active simultaneously; in any concrete deployment/run the decisive right must still have a reconstructable owner. |
| `C` | The VSM function is established and a first-party primitive specifically exposes the relevant decisive decision or feedback path, but the developer must still compose the autonomous actor, authority, independence, or closure loop. |
| `C(P)` | The `C` condition is established **and** the same function also has a distinct first-party parent-governed mode that is operationally closed. |
| `P` | **S3, S4, or S5 only.** The function is established and an operationally closed parent-governed mode exists, but no first-party `A` or `C` autonomous mode is established at the reviewed boundary. |
| `—` | Within the reviewed standard-distribution boundary, no material first-party path for the function is supplied. Under Methodology `0.3.3`, the assessment records the surfaces inspected, plausible first-party paths checked, and why none closes the function. This does not prove that the function can never be built. |
| `?` | The reviewed primary evidence is insufficient to establish either a positive path or a defensible no-path conclusion. |

`A`, `C`, and `P` describe ownership arrangements, not maturity levels. `A(P)` and `C(P)` add a supported parent-governed mode; they do not mean partial autonomy and must not be converted to numeric weights.

Under Methodology `0.3.3`, `—` is a documented absence conclusion rather than a fallback for incomplete search. If the inspected boundary cannot support the required absence scope, use `?`.

**Methodology `0.3.7` calibration (unchanged threshold):** `—` is a defensible *bounded* no-material-first-party-path conclusion after the plausible shipped paths are checked; it is not proof of impossibility after exhaustive inspection of every imaginable extension. Hypothetical future code alone is not grounds for `?`. However an unexamined plausible currently shipped path, an unresolved supported mode, or materially incomplete boundary coverage warrants `?` when no positive claim can be established. Name the unresolved evidence wherever identifiable, and always consider supported positive and parent-governed modes first. See [negative-state-calibration.md](negative-state-calibration.md). Never choose symbols to achieve target corpus frequencies.

For `A(P)` and `C(P)`, the assessment also records a two-row mode matrix (base mode and parent mode) with decisive owner, trigger, closure, and evidence. This makes the already-existing multi-mode semantics reconstructable without changing the state meaning.

A parent-governed mode is not established merely because a human can edit configuration, stop a process, approve a PR, or invoke an extension point. The relevant S3/S4/S5 function must first be established, and the parent path must itself contain a legitimate decisive right plus a return/closure path into subsequent operation.

## Publication boundary

The Methodology intentionally distinguishes **what can exist organizationally** from **what it publishes as a useful ownership state for an autonomous agent harness**.

- **S1:** `P` is not published. Included harnesses are expected to establish autonomous operational ownership; a system whose ordinary S1 decision right remains human-owned does not receive `S1=P` merely to keep it inside the autonomy table.
- **S2:** `P` is not published. Human coordination can exist in real organizations, but ordinary parent/human coordination between S1 units is outside the Methodology's parent-mode notation for autonomous harnesses.
- **S3:** `P`, `A(P)`, and `C(P)` are permitted as explicit supervisory/current-control topologies.
- **S3*:** parent-mode notation is not published in the `0.3.x` line. Audit is classified through complementary access, independence, audit judgment, ownership, and feedback.
- **S4:** `P`, `A(P)`, and `C(P)` are permitted as explicit parent-assisted adaptation topologies.
- **S5:** parent governance is the canonical `P` case because identity / ultimate-policy authority can legitimately remain at a parent recursion while the return-to-operation loop is complete.

This boundary is methodological, not ontological. It does not claim that human-owned S1, S2, or S3* are impossible. It says those cases are not useful `P` publication states for the autonomous-harness assessment target.

## Decision order

Do not choose a state from component names or feature lists. Use this order:

1. establish the VSM function at the declared system boundary;
2. identify the disturbance or variety it regulates;
3. identify the decisive decision right or feedback path that closes the function;
4. identify the owner of that right in each first-party mode being claimed;
5. separate supporting/enforcement machinery from ownership;
6. establish the return/closure path into subsequent operation where required;
7. classify the autonomous base mode as `A`, `C`, `—`, or `?`;
8. for S3/S4/S5, add `(P)` only when a distinct parent-governed mode is independently established; use standalone `P` when the parent mode is the only positive ownership mode established.

The notation does not relax the function-first rule. A human, maintainer, approval gate, roadmap, or issue tracker does not establish S3, S4, or S5 merely because it is present.


## Boundary reachability

A positive ownership state is boundary-relative. The actor or construction path used to justify `A`, `A(P)`, `C`, `C(P)`, or `P` must be reachable in the declared first-party operating/deployment mode. A development-only, dogfood, test/eval, CI/release, contributor, or governance actor in the same repository does not become part of the assessed harness merely by co-location.

For `A`, the autonomous decisive actor and closure must be available in the supported assessed mode. For `C`, a function-specific first-party construction path must be intentionally exposed to that boundary, while actor, authority, independence, or closure may still require composition. A concrete dogfood implementation can strengthen evidence that the constructor is real without changing the target boundary's ownership state.

## S1: autonomous runtime vs. developer composition

Classify S1 by the **decisive operational action/feedback loop**, not merely by who instantiates, configures, or connects the harness. The existing function-first, owner, first-party boundary-reachability, and closure requirements still apply.

- **`S1=A` candidate:** a supported first-party operating/deployment mode provides an autonomous agent that chooses meaningful operational actions, invokes or executes them, observes their outcomes, and can use those observations for subsequent operational choices. Developer-authored prompts, model selection, tool bindings, roles, workflow nodes, and configuration do not, by themselves, make the autonomous owner developer-composed. A local autonomous S1 loop can exist inside an otherwise deterministic graph or orchestrator; a supported optional agent mode can qualify even when not enabled in every deployment.
- **`S1=C` candidate:** a **function-specific first-party S1 construction path** is intentionally exposed at the assessed boundary, but the developer must still compose the autonomous decision owner, its authority, or the material action/observation/next-decision closure. Merely instantiating or configuring an already implemented autonomous agent is **not** sufficient grounds for `C`. Generic graph/tool/LLM APIs alone are not an S1-specific constructor witness.
- **Insufficient evidence:** a class name, README assertion, isolated LLM invocation, or available generic tool API does not establish autonomous ownership. When only a deterministic orchestrator has been examined and a supported agent path remains plausible, inspect that agent-specific route before deciding. If material in-boundary evidence is unresolved, preserve `?` where permitted by the existing evidence rules, and apply the existing S1 inclusion/exclusion boundary rather than inventing a positive grade.

Use the **existing assessment fields** to reconstruct the S1 unit and environment, decisive next-action owner, action → observation → subsequent-action closure, and reachability in a supported first-party mode. For `S1=C`, name the **exact missing autonomous owner, decision authority, or closure element**; do not infer it from developer setup alone.

### Non-gold S1 contrast scenarios

These are **evidence questions, not preapproved state labels**. The source and reviewed deployment boundary, not the example's description, determine an actual assessment.

1. **Autonomous agent nested in an authored workflow:** a developer wires a supported first-party agent node into a deterministic graph, but primary source shows that the agent independently selects tool actions, consumes tool results, and decides the next action in that supported mode. Assess `A` eligibility from this inner runtime loop, not the outer graph's deterministic edges; check reachability and closure before assigning any state.
2. **Constructor-only path:** an SDK exposes a first-party S1-specific agent/action constructor, but the developer must implement the autonomous owner or connect the observation back into the next discretionary action. A source-proven S1-specific path may support `C`; a generic LLM or tool/graph builder without such a path does not automatically qualify for `C` or `A`.
3. **Unresolved, broken, or adjacent agent runtime:** a workflow advertises an agent but the only proven path is a demo, development fixture, external runtime, or a supported-mode guard whose real action/feedback closure has not been established. Do not borrow adjacent autonomy or award `A`; investigate the plausible in-boundary path and use the existing `?`, bounded absence, or exclusion procedure as evidence warrants.

This clarification does not revise Profile semantics, the `A`/`C` definitions, positive-evidence thresholds, required artifact fields, or historical Index decisions.

## S2 constructor threshold

`C` does not mean "this framework has communication or orchestration primitives from which S2 could be programmed." The S2 function must already be established before any positive state is assigned.

For positive S2, first reconstruct the Profile witness:

1. distinct S1 operational units at the declared recursion level;
2. a specific actual or structurally evidenced interference, conflict, or oscillation arising from their interaction;
3. a first-party coordination relation specifically capable of attenuating that disturbance;
4. a feedback path by which the coordination result can alter subsequent S1 behaviour.

Only after that functional witness exists should ownership determine the state:

- `A` when an autonomous agent owns the decisive coordination discretion and the loop is closed in the standard setup;
- `C` when a first-party **S2-specific** decision/feedback path is present but the developer must still compose the autonomous actor, authority, or closure;
- `—` when the reviewed boundary supplies only generic communication/routing/shared-state primitives with no material first-party S2-specific path;
- `?` when evidence is insufficient to decide.

A mailbox, queue, shared task board, graph edge, speaker selector, lifecycle API, or dependency field is not enough for `C` merely because it could participate in a future coordination design. Evidence must tie the primitive to regulation of the identified inter-S1 disturbance.

## Ownership rules

**Decision authority is not enforcement authority.** A runtime can meter, block, kill, queue, serialize, persist, or validate an already-selected constraint without owning the organizational choice behind it. Do not award `A` because deterministic machinery has hard enforcement power; award `A` only when an autonomous agent owns the decisive organizational discretion for the mapped function.

When ownership is ambiguous, use the Profile's counterfactual owner test: conceptually remove the candidate owner while leaving supporting machinery in place. If materially the same discretionary organizational decision still occurs, the removed actor probably did not own that right. If only enforcement of a preselected rule remains, that supports ownership elsewhere.

Hybrid implementation is normal. An `A` function does not require every line of the closure loop to be agentic; it requires the relevant organizational discretion to be agent-owned and operationally closed.

`A(P)` and `C(P)` are **multi-mode capability notation**, not simultaneous dual ownership. For example, a self-hosted harness may support an autonomous S3 mode and a separately selectable operator-governed S3 mode. The assessment may record `S3=A(P)` when both are first-party and evidenced, while a concrete deployment still has one reconstructable decisive owner at a time.

A `P` mode may be operationally strong and intentionally retained at the parent recursion. This is not a defect by itself.

## Optional S3* contrast scenarios for on-demand reviews

For the specific claim, distinguish who requests the review, who can challenge the evidence, who makes the audit judgment and who can act on its return. For example, an operator might request a review and decide on repairs while a supplied reviewer owns the findings. Check whether the operator also selects or restricts the evidence in a way that compromises independence.

- **Command and access.** Compare [FreeHand’s command expansion](https://github.com/microsoft/FreeHand/blob/ba4c0a5cd185b03b1cec4a973429ff9d2a06ff0f/src/freehand/usercommands.py#L68) and [Python Agent Harness’s review instructions](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/prompts/review.md#L13). Trace how the reviewer actually obtains the diff and source files. If the author omitted a problem from the summary, could this path discover it? Consider how [retained history](https://github.com/beacoder/python-agent-harness/blob/fd001c2dfe200fea6c1e11c4d47e64e24f012334/python_agent_harness/tui/commands.py#L345) affects the particular claim.
- **Invocation and feedback.** Compare [casm’s provider request](https://github.com/michaloo/casm/blob/5249830a052bc373e12d9719e14008f4ca72d962/packages/server/src/providers/codex.ts#L1251) with [Poly’s optional detached chat](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/engine.ts#L5775) and [inline review request](https://github.com/IluvatarLabs/poly/blob/c2f336e69e41e5f4951a87af7e3b68c38667b02f/src/codex.ts#L1677). What does the assessed product supply, what depends on the provider, and where do findings actually reach a control decision? If proposing `C`, identify the specific remaining developer composition step. A manual trigger or a human repair decision alone does not establish that step.
- **Judgment and enforcement.** In [Squadron](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L1635), trace the observations available to the validator, its judgment and the [revision decision](https://github.com/Nutomic/squadron/blob/99234eb023487cfd2e6959e38989708d8a0c3260/crates/orchestrator/src/pipeline.rs#L923) separately. Check whether the available evidence is sufficiently independent even when the report and the observations disagree.

These questions supply no target labels. No new fields, mandatory separate model, automatic repair or change to the publication boundary are implied. Keep a plausible but unresolved shipped path distinct from a supported absence finding.

## Parent-governed S3 mode

Use `P` or add `(P)` to S3 only when the S3 function is already established at the declared recursion. Evidence must show:

1. a whole-system view of relevant current operations at that recursion;
2. a real current-control decision over resources, commitments, priorities, constraints, accountability, synergy, or intervention;
3. a legitimate parent human, institution, higher recursion, or explicitly evidenced distributed parent arrangement owns that decisive right in the parent mode;
4. supporting machinery is separated from the parent decision owner;
5. the decision returns to and changes subsequent current operation.

An isolated human edit, approval, merge, emergency stop, or local task correction is not automatically S3 parent governance. The cited decision must actually regulate current operations on behalf of the whole at the declared boundary.

## Parent-governed S4 mode

Use `P` or add `(P)` to S4 only when the S4 function is already established at the declared recursion. Evidence must show:

1. externally or future-relevant distinctions are sensed;
2. adaptation options are developed from those distinctions;
3. a legitimate parent human, institution, higher recursion, or explicitly evidenced distributed parent arrangement owns the decisive adaptation judgment or feedback right in the parent mode;
4. there is a path back into present capability / S3;
5. subsequent operation or capability can change under the returned decision.

A roadmap, research note, issue, backlog, learning loop, or human idea is not automatically S4. The evidence must reconstruct an outside-and-then adaptation loop.

## Optional S4 contrast scenarios for software and model changes

First fix the unit of analysis. A change to an installation can affect its next session even when the current session has no right to change the installation. Keep the same unit when examining the external change, the adaptation option, the decision and its return.

- **An offered release.** [OmpDeck](https://github.com/lavinhoque33/omp-deck/blob/792cbff3d8c2ab041e03dcc33c5583fba38b4694/README.md#L480-L490) offers `Update and restart` or `Skip this version`. [Pipkin](https://github.com/garywu000/pipkin/blob/46f759914189847d24cece8f1f42cb8de647a1ff/README.md#L160) offers a staged update and restart. In either case, what does the evidence tell us about the consequences of adoption for this installation's future work? Which judgment is supplied by the supported parent arrangement, and which part would we have to assume about a user?
- **A successful installation.** [Mission Agent](https://github.com/Gabriele333/mission-agent/blob/c2a0c6c8a6fe1b3d23ee2bc47383a65691c087ff/src/maintenance/update.ts#L306) checks the version after starting a service and handles failure. [APInex](https://github.com/Apinex-AI/APInex-CLI/blob/a12aa71e8baa867d68476824073d8330294283cb/src/index.mjs#L3495) invokes npm's `latest` after displaying a candidate. Distinguish the version shown, the action authorized and what later runs can load. A verified installation helps establish the return path. What evidence explains how the option was developed or judged?
- **Consequences for current capability.** [OMP Web](https://github.com/ompweb-dev/ompweb/blob/b377b0d221c5605860d65634f00c5da68a3666bb/lib/upgrade-plan.ts#L177) compares candidate protocols with the current worker inventory. [Kura](https://github.com/charliie-dev/kura/blob/fd1189b12bb1455cea529f430e40f41653d132cd/plugins/agent-update-check/skills/agent-update-check/SKILL.md#L67) asks for recommendations grounded in the installed configuration. Identify what could change the proposed action if the release stayed the same but the current deployment differed. Trace who can accept, defer or reject the change and how the decision reaches later operation.
- **Choosing a model.** [LiteMiyu](https://github.com/miyu-agent/litemiyu/blob/e20509e243b55aac807b7d7ed0d45cde60262d66/crates/litemiyu/src/app/models.rs#L130-L150) changes the default and updates the current session when one exists. [hrn](https://github.com/hrn-rs/hrn/blob/1b2044d009641dd08b9bf320fa4ee5ad6080c0ad/crates/bins/harness/src/chat/roles.rs#L98-L145) separates a persistent role assignment from a temporary switch. Which part addresses a future capability issue at the assessed recursion? Saving a setting tells us where a choice takes effect. Look separately for evidence of the judgment behind it.
- **A constructor claim.** Compare [Inferpal’s first-run selection](https://github.com/EstaxNet/Inferpal/blob/c9888bd709cb1516f8dbb3164883e15e2fd2a650/Inferpal.Core/Services/Inference/ModelCatalog.cs#L278), [KaroX’s saved provider constraint](https://github.com/kar0777/KaroX/blob/46fe2d69a284d8e73b1cd926104c60a6e1f916b2/src/karox6/core/session.py#L1365) and [OpenOutbound’s strategy proposal operation](https://github.com/xyluxx/openoutbound/blob/bc158cac6548ab54699442d159cc2130570b9a78/skills/openoutbound/SKILL.md#L63). For a proposed `C` base, identify the intentionally exposed S4 decision or feedback path and the part a developer still composes. A fixed rule can be part of that path. Its mere execution does not identify the construction step. Assess any parent mode separately.

These examples prescribe no target labels. A human approval, an automatic check or a restart alone cannot settle the mapping. A parent may exercise prospective judgment without an automated planner. No particular number of options, deployment model, trial, version pin or new field is required. Check other supported paths before applying the existing [negative-state guidance](negative-state-calibration.md).

## Parent-governed S5 mode

Use `P` or add `(P)` to S5 only for an identity/ultimate-policy path. It requires:

1. the disputed/proposed matter is genuinely identity- or ultimate-policy-level at the chosen recursion;
2. the matter reaches a legitimate parent human, institution, higher recursion, or explicitly evidenced distributed parent arrangement;
3. the parent makes the authoritative decision in the parent mode;
4. the decision returns into the harness/system;
5. subsequent operation is governed by that returned decision.

`S5=A(P)` is valid when the standard distribution genuinely supports both an internally agent-owned S5 closure mode and a distinct parent-governed S5 mode. This does not mean two ultimate authorities act simultaneously; it means the harness exposes two evidenced first-party ownership configurations.

An ordinary task approval, permission prompt, verifier escalation, or accept/retry/abandon choice does not become S5 merely because a human has final say over that operational event.

## Distributed OSS parent arrangements

Open-source harnesses may be operated or developed by multiple independent contributors whose local agent runs, transcripts, credentials, and runtime state are not centrally visible. Lack of shared private execution context does not force all human authority into S5.

A distributed parent arrangement may own S3, S4, or S5 rights when primary evidence establishes the relevant function, legitimate decision holders, and return/closure path at the declared recursion. Examples of evidence may include maintainer decisions, accepted proposals, issue/PR governance, release decisions, public operating constraints, or other repository-visible closure paths.

Do not infer organization-level parent governance from the mere existence of multiple contributors. A contributor's local intervention may establish ownership only at a lower recursion if no organization-level function/closure can be reconstructed.

## Self-hosted and non-human organizations

A self-hosted OSS harness may intentionally expose parent-governed S3/S4/S5 modes to the operator while also supporting autonomous modes. `A(P)` and `C(P)` make that optional parent path visible without collapsing it into the autonomous base state.

Conversely, an intentionally non-human organization such as a swarm may establish `S3=A`, `S4=A`, or `S5=A` without any parent-governed mode. Absence of `(P)` is not evidence that the function is absent; it means no qualifying first-party parent mode is established at the reviewed boundary.

`C` is intentionally narrow. General framework expressiveness is not enough. A generic graph, tool API, hook, callback, or extension point does not receive `C` merely because a developer could build the VSM function with custom code.

For included autonomous harnesses, S1 should normally be `A`; if the standard distribution does not establish an autonomous operational decision/action loop, use the index exclusion state rather than forcing an S1 classification.
