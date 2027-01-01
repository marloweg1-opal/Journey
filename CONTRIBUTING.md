# Contributing to Journey

Journey is an active, human-governed prototype. Questions, reproducibility
reports and bounded use cases are welcome even if you do not intend to submit
code.

## Ways to engage

- **Ask a question:** use the
  [question template](https://github.com/marloweg1-opal/Journey/issues/new?template=question.yml).
- **Try the public walkthrough:** follow the read-only demo in the
  [README](README.md#public-prototype-what-is-available-now).
- **Report a reproducibility problem:** include your operating system, Python
  version, command and redacted output.
- **Suggest a use case:** describe the human problem, the information Journey
  would need and the action it must not take without approval.
- **Propose a code change:** keep it narrow, explain the behavior being changed
  and include or update tests where practical.

## Contribution boundary

Do not post credentials, private inventories, personal media, absolute home
directory paths, machine logs or real recovery records. Synthetic examples are
preferred. A passing test demonstrates behavior; it does not grant Journey new
authority over a real machine.

Changes that introduce file mutation, persistent observation, personal-data
storage or external AI providers require an explicit threat and authority
review. Default-deny behavior should remain default-deny.

Contributions should support meaningful participation: show whether a person can understand, question, correct, refuse, and verify the behavior. Include relevant failure and refusal cases, not just successful outcomes. Distinguish simulated, tested, installed, and operational evidence.

## Reuse, attribution and provenance

Prefer mature existing machinery when it fits the need, rather than rebuilding it. Before adding a dependency or adapting code, identify its upstream project, exact version or commit, license, the files or behavior reused, and required notices. Explain why it fits the intended purpose, what authority it needs, and how it can be removed or replaced.

- Preserve existing copyright and license notices; do not relabel third-party code or assets as original Journey work.
- Update the dependency declarations and [third-party credits and notices](THIRD_PARTY_NOTICES.md) alongside the change. Distinguish a separately installed tool from copied, modified, or bundled material. Identify research references and evaluated tools as such until they are actually adopted.
- Document material AI assistance and the scope of human review and testing. Do not imply that generated output establishes either original authorship or license clearance.
- When origin, licensing, or scope is uncertain, identify the gap before incorporating or distributing the material.

## Project vocabulary

- **Journey** is the public product and repository identity.
- **Mini ARK** / `mini_ark` is a legacy implementation name retained where an
  immediate rename could break a working installation.
- **The Archive** is the wider body of software work.
- **Project ARK** is the distinct Archival Resonance Kernel, not the umbrella name.
- Project-specific language belongs in an integration profile rather than the
  Journey core.

## What makes a useful issue

A useful report answers four questions:

1. What were you trying to understand or accomplish?
2. What did you expect Journey to do?
3. What happened instead?
4. What information can you share safely to reproduce it?

Uncertainty is acceptable. Private data is not required to participate.
