# Methodology versioning

The OpenSiro VSM pipeline has two semantic release lines and one exact data-state identity:

```text
VSM Harness Profile version
        ↓
VSM Harness Methodology version
        ↓
vsm-harness-index @ Git revision
        ↓
TLDR.md / RANKINGS.md generated views
```

## Profile version

`vsm-harness-profile` owns the normative meaning of S1, S2, S3, S3*, S4, S5, recursion, autonomy, variety, escalation, organizational function, decision ownership, and closure.

A Profile version answers:

> What do the organizational concepts mean?

## Methodology version

This repository has one Methodology release line. Its version is stored in:

```text
skills/assess-vsm-harness/VERSION
```

The Methodology version covers the procedural contract used to turn evidence into corpus outputs:

- repository assessment and evidence requirements;
- local ownership notation and classification procedure (`A`, `A(P)`, `C`, `C(P)`, `P`, `—`, `?` in `0.3.x`);
- assessment artifact/provenance contract;
- ordered cohort-relative signature synthesis;
- deterministic ranking projection rules;
- validation rules that enforce those procedures.

Assessment, synthesis, and ranking do **not** receive independent semantic versions while they are released and consumed as one methodology. A change to any of those procedural semantics bumps the single Methodology version and is described in the changelog.

The Methodology version answers:

> How do we turn repository evidence into assessments and corpus views?

### Compatibility field names

Existing assessment front matter uses:

```yaml
generated_assessment_procedure_version: ...
assessment_procedure_version: ...
```

These names are retained as compatibility storage keys to avoid a corpus-wide schema migration. Their values identify the VSM Harness **Methodology version as applied to assessment generation or current assessment validation**. Renaming the keys is not required to simplify the release model.

`generated_assessment_procedure_version` is immutable origin metadata. A reassessment under a newer Methodology updates only the current `assessment_procedure_version` after the assessment has actually been revalidated; it does not rewrite the generation version.

## Methodology 0.3 ownership-mode boundary

Methodology `0.3.0` introduced composite parent-governed mode notation for S3, S4, and S5 while keeping Profile `0.2.1` semantics unchanged. Methodology `0.3.1` clarifies the intended publication boundary without changing that state set.

The composite symbols:

```text
A(P)
C(P)
```

mean that the base autonomous mode (`A` or `C`) is established and a distinct first-party parent-governed mode for the same function is also operationally closed. Standalone `P` remains available when a parent-governed mode is established but no first-party `A` or `C` autonomous mode is established at the reviewed boundary.

This is multi-mode capability notation, not simultaneous ownership. In any concrete deployment/run the decisive organizational right still has one reconstructable owner at a time.

The parent-mode publication boundary is intentionally asymmetric:

- S1 and S2 do not publish `P`, because the Methodology targets autonomous AI agent harnesses rather than every human-owned organizational topology that can exist in practice;
- S3 and S4 permit `P`/`A(P)`/`C(P)` as explicit supervisory/current-control and adaptation exceptions, including self-hosted and distributed OSS cases;
- S3* does not publish the parent modifier in the `0.3.x` line; audit remains classified through complementary access, independence, judgment ownership, and feedback;
- S5 is the canonical parent-governed case because identity / ultimate-policy authority may legitimately remain at a parent recursion while the return-to-operation loop is complete.

This is a Methodology publication decision, not a claim that human ownership of S1, S2, or S3* is impossible in broader organizations.

Because the `0.3.0` change can alter canonical assessment vectors without any upstream repository change, migration into the `0.3.x` ownership notation is a Methodology reassessment event, not a textual version bump. Existing assessments must not receive `(P)` by search-and-replace from human involvement, self-hosting, approval hooks, or maintainer activity. The relevant S3/S4/S5 function and each encoded ownership mode must be reconstructed from primary evidence.

Methodology `0.3.1` is patch-level clarification of that boundary. Correct `0.3.0` assessments do not require vector changes merely because the patch was released; an assessment advances its current Methodology provenance only after normal successful revalidation.

Methodology `0.3.3` is a further patch-level reproducibility release. It synchronizes the bundled normative snapshot to compatible Profile `0.2.2`, requires an explicit absence scope for `—`, requires a reconstruction matrix for `A(P)` / `C(P)`, adds a structural assessment completion checker, and restores durable release tracking. None of those changes redefine VSM functions, ownership states, or ranking semantics. Existing assessments keep their current Methodology provenance until they are normally revalidated. Version `0.3.2` was not published; the release line advances directly from `0.3.1` to `0.3.3` by maintainer decision.

Downstream Index tooling must support `A(P)` and `C(P)` parsing, validation, rendering, and ranking projection before canonical assessments using those symbols are admitted.

## Index revision

`vsm-harness-index` does not need an independent semantic version for every corpus or schema change. An exact Git revision identifies the complete published state, including:

- catalog and admission state;
- canonical assessments and their provenance;
- reassessment history;
- cohort-relative signatures;
- validation/rendering implementation;
- generated `TLDR.md` and `RANKINGS.md`.

An Index revision answers:

> What exact corpus and generated result state are we looking at?

If the Index later exposes a separately consumed stable external schema/API, that interface may justify its own format version. Do not introduce one before such a compatibility boundary exists.

## Generated views

`TLDR.md` and `RANKINGS.md` are materialized views of one Index revision. They do not have independent semantic versions.

- `TLDR.md` combines canonical assessment vectors with cohort-relative signatures produced under the Methodology.
- `RANKINGS.md` is the deterministic ranking projection defined by the Methodology and implemented by the Index.

Under Methodology `0.3.x`, ranking still measures agent-owned mode coverage: `A(P)` has base `A`, `C(P)` has base `C`, and parent-mode presence remains descriptive rather than weighted.

A change to Profile semantics may require reassessment. A change to Methodology semantics may require reassessment, re-synthesis, re-ranking, or regeneration depending on the affected procedure. In every case the resulting exact state is captured by a new Index Git revision.

Methodology `0.3.4` is a patch-level validator correction over `0.3.3`. It fixes the structural completion oracle so `S3*` headings are parsed as `S3*` rather than being consumed by the `S3` heading matcher. The assessment format, VSM mappings, ownership states, evidence thresholds, ranking projection, bundled Profile `0.2.2`, and `0.3.3` reproducibility requirements are unchanged. `0.3.4`'s checker also accepts `0.3.3` artifacts because the structural contract is identical; current assessments should still record the current Methodology version when newly produced or revalidated.

Methodology `0.3.5` is a patch-level boundary-provenance clarification aligned with Profile `0.2.3`. It requires new/revalidated assessments to distinguish credited operating/distribution surfaces from adjacent first-party surfaces and to record boundary reachability for every positive state. It does not change VSM semantics or the ownership state set; historical false positives exposed by the rule are same-ref corrections rather than migration impact caused by the release.

Methodology `0.3.6` is a patch-only normative-dependency/provenance update aligned with Profile `0.2.4`. Profile `0.2.4` clarifies the existing algedonic signalling concept by separating exceptional signal/channel transport from scheduler/status state and from the S3/S4/S5 authority that may receive and close the matter. The Profile release declares `compatibility: compatible` and `assessment_impact: none`. Methodology `0.3.6` therefore preserves the `0.3.5` assessment schema, ownership notation, evidence thresholds, boundary-reachability requirements, synthesis procedure, and ranking projection unchanged. Existing canonical assessments do not migrate or change vectors solely because this release exists; current provenance advances only through normal successful revalidation, while `generated_*` provenance remains immutable.

Methodology `0.3.7` is a **calibration-only procedural patch**. It explains how the existing `—` bounded no-material-first-party-path conclusion differs from `?` when material in-boundary evidence is unresolved. It introduces a non-normative comparison guide, no new threshold, required artifact field, ownership state, Profile dependency, synthesis/ranking behavior, or automatic corpus migration. Reassessment/correction is separate under Index provenance and publication controls; immutable generation origin is not modified.

Methodology `0.3.8` is a non-normative positive-evidence calibration patch over `0.3.7`: optional R1–R10 review questions, immutable source anchors and a reproducible 20-recent-plus-12-targeted / 23-distinct convenience sample. It changes no VSM function, ownership state, classification threshold, assessment field, synthesis or ranking rule. Structural completion requirements remain exactly those of `0.3.5+`, extended to accept `0.3.8` as compatible. Historical Index vectors and immutable generation provenance do not automatically change, and frozen research protocols retain their pinned Methodology.

Methodology `0.3.9` is a compatible **S1 ownership calibration patch** over `0.3.8`. It prevents inferring `S1=C` merely from developer instantiation/configuration of a supported first-party autonomous agent, without automatically classifying agent-in-workflow nodes as `A`. A `C` claim still needs an evidenced S1-specific constructor with a named missing autonomous ownership, authority or closure element; an `A` claim still requires a supported reachable agent-owned operational loop. The added non-gold contrast scenarios and existing-field guidance introduce no Profile `0.2.4` change, state redefinition, new evidence threshold, required field, semantic oracle, synthesis/ranking change, or automatic historical Index migration. Disputed grades remain subject to independent same-ref source review and existing Index gates.


Methodology `0.3.10` is a compatible **structural-validator correction** over `0.3.9` ([Skills #65](https://github.com/opensiro/vsm-harness-skills/pull/65)). The checker now scopes fields and absence evidence, validates complete composite rows, reports inconsistent or duplicate states and partial origin pairs, distinguishes skipped files from passed files, and offers opt-in exact-version checking. Suspicious link refs and selected historical inconsistencies remain advisory. These changes enforce the existing artifact contract; they do not change Profile `0.2.4`, ownership thresholds, required fields, synthesis/ranking, or the meaning of any state. Existing records retain their historical provenance and frozen contracts; the Index decides when to activate a new Methodology. Experimental interpretation work in #63/#66 and the S5 discussion in #64 are outside this release.

## Release tracking

Every explicitly versioned Methodology release from `0.2.0` onward must have both an immutable lightweight Git tag `v<version>` and a GitHub Release pointing to the same target commit. A deliberately skipped version such as `0.3.2` has no changelog release heading and therefore creates no release obligation. The release body is generated from the corresponding `CHANGELOG.md` section plus the exact release target; it is not a separately maintained semantic source.

`.github/workflows/publish-methodology.yml` is the persistent publisher. A change to `skills/assess-vsm-harness/VERSION` on `main` publishes the new version after merge. The workflow is idempotent: an existing tag must already point to the requested target, and an existing release is reused rather than rewritten. Manual dispatch exists only for repair/backfill with an explicit version and target SHA.

The first persistent-publisher run also repairs historical release-tracking gaps for Methodology `0.2.0`, `0.3.0`, and `0.3.1`, whose canonical targets are `2ecff4bf70a4deaac64240b8838d5123ed3ca61f`, `9dd5a7be254912aae2a51fb4b118fb492d7f44ba`, and `01e13e595c101bd526fd1913863bfd8170f08116` respectively. Those versions existed in the Methodology contract but did not all receive durable public release surfaces after the earlier one-shot publisher lifecycle.

Scheduled CI runs `scripts/check_release_tracking.py` so a future changelog version cannot remain silently present without both public release surfaces.

## Current contract

At this release boundary:

```text
Profile:     0.2.4
Methodology: 0.3.10
Index:       exact Git revision
```

The bundled Profile is synchronized to exact upstream release target `d5f2f8027b37eea3257192b8d0a5c9056c0c2837` (Profile `0.2.4`; `PROFILE.md` blob `e32b02e89332205fdf57691272a1babea6693754`).

The Profile and Methodology are versioned contracts. The Index commit is the immutable identity of a particular corpus/output state.

Frozen downstream work keeps its declared historical contract. In particular, Index Reassessment R1 remains on Profile `0.2.0` / Methodology `0.2.1`; releasing this active contract does not silently migrate that round or any existing canonical assessment.
