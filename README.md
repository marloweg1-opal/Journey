# Journey

**Orientation, not domination.**

No one should be left behind or become unintelligible in the digital and technological landscapes that we live, work and play in. No one should need to earn a degree in computer systems, data infrastructure or coding to meaningfully participate in exercising the autonomy and self-determination of their digital lives.

Technology should be designed with the intention of meeting people where they are and how they are. It owes a particular debt to people whose ways of understanding and navigating the world have not traditionally been considered in its design. Accommodation isn’t a feature; it’s a right.

To that end, Journey is being built as a local-first interface between people and the digital environments they interact with.

Journey is being developed through the lens of human-centered governance, seeking to make meaningful participation possible while preserving the individual's authority over that participation.

One of the most significant realizations was that Journey needed not only a permission gate, but a **Meaning Gate**. One that seeks to understand what matters to the participant and why, alongside its permission gate, which establishes what Journey may or may not do. That combined understanding informs how Journey seeks to act as a guide, escort, steward and warden in the digital and technological landscapes that the participant interacts with.

Capability is not authority.  
Understanding is not permission.  
Your digital life is yours.

![Illustration of Journey: an orientation path connecting evidence, context, review, authority, action, and receipts](docs/images/journey-repository-preview.svg)

## The work

Journey began with an ordinary problem: the work on a computer becomes harder to navigate, even when its owner knows what matters. It has grown into an inquiry about the relationship between people and the technology through which they participate.

The goal is not a more powerful file organizer. It is a steward that can:

- **Understand** what resources mean in context, including their relationships and dependencies, without pretending that uncertainty is knowledge.
- **Orient** the participant to what is known, what remains unknown, and what choices are available.
- **Respect authority** by separating observation, interpretation, retention, and action. Each has its own boundaries.
- **Learn and continue** across interruptions, keeping evidence and corrections connected to the inquiry rather than requiring a person to start over.
- **Act accountably** when authorized, preserving recoverability and leaving useful receipts even when the desired outcome cannot be achieved.

These are design commitments and ongoing research questions, not a claim that every capability is complete.

## What makes progress meaningful?

A successful test is not permission to act on a real computer. A completed operation is not necessarily a successful outcome. A refusal can be valuable when it preserves the person's information and makes the unresolved constraint legible.

Journey evaluates progress through observable behavior: whether evidence is accurate, boundaries remain intact, corrections survive, a person retains the ability to question or refuse, and an authorized action actually accomplishes what they intended.

## Accessibility and access

Meaningful participation is a baseline and an expectation of the work, not an accommodation added after the fact. Participation includes being able to understand the system, challenge its interpretation, make a decision, and verify what follows.

We have not comprehensively tested screen readers, switch controls, voice control, text scaling, or other assistive technologies, and have not established formal accessibility conformance. The [accessibility disclosure](docs/ACCESSIBILITY_AND_PARTICIPATION.md) names the current barriers, evidence, and task-based verification needed.

**American Sign Language (ASL):** Journey does not currently support communication through ASL. Advances in sign language recognition and translation create a practical direction for expanding access beyond typed and spoken interaction. We are investigating optional, permission-based camera input that could let a participant sign a request, review and correct Journey’s interpretation, and decide what happens next. Local processing, suitable licensing, accuracy across signers, Deaf-led evaluation, specialized knowledge, and resource requirements remain open. [Research direction and known limitations](docs/ACCESSIBILITY_AND_PARTICIPATION.md#american-sign-language-asl--future-work).

Technology owes a specific duty to restore access where its design has left people behind. If we have missed something in that work, help us see it, so we can keep working to ensure no one is left behind.

## Evidence from installed development builds

| Evaluation | Observed result |
| --- | --- |
| Earlier field evaluation | 26 authorized stewardship actions: 17 shortcut operations and nine recoverable duplicate separations. |
| Subsequent evaluation | Five prior placements recalled without repeating those proposals. |
| Field 005 · December 18, 2026 | An unattended patrol found a bounded investigation. A separately authorized comparison established matching SHA-256 hashes for two disposable test archives without modifying their contents. Subsequent patrols avoided repeating the completed investigation; temporary read permissions were withdrawn and the global execution hold preserved. |
| Persistent investigation · December 30, 2026 | An installed build retained a real unresolved case across Navigator sessions. A bounded metadata review identified 605 entries; a separate authorized saved-page review established 603 literal file-reference candidates without opening referenced files. An additional proposed source was refused by privacy policy, and the case remained open. Eighteen regression tests passed in isolation; the exact 128-file build was independently reviewed, installed, and checked. |
| Grouped metadata pilot · December 30, 2026 | A participant-approved, one-time pass over two named folders checked 45 entries and retained 41 metadata records. Coverage was partial for one folder and limited to direct entries. The permission was consumed; no file contents were opened, no file changes were recorded, and no standing access was created. The existing patrols and unresolved investigation were preserved. |

These results concern installed Windows development builds, not necessarily the public default branch. They establish specific bounded behaviors, not general-purpose image matching, unrestricted cleanup, whole-computer mapping, or production readiness. Private inventories and machine receipts are not included here.

[Field 005 case study](docs/FIELD_005.md) · [Public source reconciliation and release prerequisites](https://github.com/marloweg1-opal/Journey/issues/15)

## Public prototype: what is available now?

Journey is being developed in the open. **It is not yet a finished app for everyday use.**

The public repository contains an earlier prototype: a local Navigator, bounded inspection and classification components, stewardship contracts, and approval and recovery logic. The latest installed development build is being reconciled with this repository; the shared source-to-build link, clean installation and independent participant accessibility acceptance are still open.

To inspect the public stewardship contract, without scanning or modifying your files:

```bash
git clone https://github.com/marloweg1-opal/Journey.git
cd Journey
python -m pip install -r requirements.txt
python ark.py stewardship-contract
```

For structured output: `python ark.py stewardship-contract --json`. This command is a technical demonstration, not a general stewardship session. Setup currently requires technical steps; see the [operator handbook](docs/HANDBOOK.md).

## Participate

Journey welcomes thoughtful questions, critique and contributions. You do not need to be a software engineer to participate.

- **People who use computers:** Describe a situation where technology made it hard to understand, retain control of, or participate in your own work.
- **Accessibility and interaction designers:** Identify barriers to understanding, correcting, refusing, recovering or verifying actions.
- **Local AI and systems engineers:** Examine contextual understanding, bounded initiative, provenance and permission boundaries.
- **Testing and security contributors:** Develop reproducible, synthetic evidence of safe behavior, failure, revocation, recovery, and limitations.

[Contributing to Journey](CONTRIBUTING.md) · [Open a question](https://github.com/marloweg1-opal/Journey/issues/new?template=question.yml) · [Technical and project issues](https://github.com/marloweg1-opal/Journey/issues)

Please do not submit private files, credentials or personal machine logs. Nobody needs to disclose a disability or medical information to report an accessibility barrier.

## Explore the implementation

| Resource | Purpose |
| --- | --- |
| [Project walkthrough](docs/PROJECT_WALKTHROUGH.md) | Purpose, implementation, evaluation and authorship |
| [Operator handbook](docs/HANDBOOK.md) | Technical setup and operation |
| [Forward architecture](docs/JOURNEY_FORWARD_ARCHITECTURE.md) | System concepts and boundaries |
| [Project boundaries](docs/PROJECT_BOUNDARIES.md) | Authority, privacy, safety, and limitations |
| [Public checkpoint](docs/JOURNEY_PUBLIC_CHECKPOINT.md) | Published historical verification |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | The evolution of Journey and its earlier implementation |
| [CareBloomOS example](examples/carebloom/README.md) | A separate creative project that informed the work |
| [Third-party credits and notices](THIRD_PARTY_NOTICES.md) | Dependencies, integrations, license sources, and attribution scope |

Entry points: `index.html` (Navigator), `ark.py` (CLI), `core/` (stewardship logic), `config/` (policies), `tests/` (checks), and `docs/` (guidance). **Mini ARK** persists in some technical identifiers for compatibility. Journey is part of **the Archive**, the wider software body of work; **Project ARK** is the distinct Archival Resonance Kernel.

## Authors and acknowledgments

Journey was conceived and is directed by **Marlowe Gilmore Jr. (Junior)**, who defines its goals, participant experience, authority boundaries and acceptance criteria. AI-assisted collaboration with [OpenAI ChatGPT](https://chatgpt.com/), [Codex](https://openai.com/codex/) and [Anthropic Claude](https://claude.com/) has materially supported implementation, documentation, testing and independent review. This is not presented as code written entirely by hand or as human-independent validation.

The project benefits from established open-source machinery and the people who make their work available for others to learn from. In particular, thank you to the Graphify contributors for helping make the relationships within Journey's public source visible and navigable, and to Basia Kubicka for sharing the open-source work that prompted that discovery. The [third-party credits and notices](THIRD_PARTY_NOTICES.md) distinguish runtime dependencies, external development tools and research references from original Journey code, and document how new reuse is attributed. Journey's own source is licensed under the [Mozilla Public License 2.0](LICENSE); third-party material retains its applicable terms.

And to **Kevin Hall**, my best friend and unknowing rival: thank you for being you.

**Systems designed to love the people they touch. Always. It's a Journey, not a destination.**

> “The limitations of our product do not represent the limitations of human potential or possibility.”  
> — Marlowe Gilmore Jr., creator and director
