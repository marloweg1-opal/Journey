# Third-party credits and notices

Last reviewed: January 1, 2027 — public source snapshot and identified development-side tools, not a complete inventory of an installed development environment.

We recognize the people and projects whose work makes Journey possible. Journey's [MPL 2.0 license](LICENSE) applies to its own covered source, not automatically to separate dependencies, software or assets.

| Project | Relationship to Journey | Upstream license and attribution |
| --- | --- | --- |
| [Python](https://www.python.org/) | Runtime and standard library | Python Software Foundation and Python contributors; [Python licenses and notices](https://docs.python.org/3/license.html). |
| [SQLite](https://sqlite.org/) | Local durable data storage, via Python's SQLite interface | SQLite authors and contributors; the core SQLite library is [public domain](https://sqlite.org/copyright.html). |
| [Pillow / PIL](https://python-pillow.org/) | Declared Python dependency for the asset pipeline and structural image validation; currently `Pillow>=10,<13` in [requirements.txt](requirements.txt) | PIL: Secret Labs AB, Fredrik Lundh and contributors. Pillow: Jeffrey A. Clark and contributors. See [10.0.0 LICENSE](https://github.com/python-pillow/Pillow/blob/10.0.0/LICENSE), [11.0.0 LICENSE](https://github.com/python-pillow/Pillow/blob/11.0.0/LICENSE), and [12.0.0 LICENSE](https://github.com/python-pillow/Pillow/blob/12.0.0/LICENSE); upstream describes the historical permission license as HPND in earlier versions and MIT-CMU in later wording. The applicable notice is the one accompanying the actual version used. |
| [Rainmeter](https://github.com/rainmeter/rainmeter) | Optional external Windows widget host; Journey contains [skin/launcher configuration](rainmeter/README.md) | Rainmeter Team and contributors; [GNU GPL v2](https://github.com/rainmeter/rainmeter/blob/master/LICENSE) applies to upstream Rainmeter. Its presence as an integration does not imply that Rainmeter itself is bundled or that Journey's code is relicensed. |

The public requirements file declares Pillow; it is not a lockfile or an inventory of every transitive component. These credits identify the known foundation and public integration, not a claim that all versions, imported snippets, assets, or separately installed development tools have been exhaustively audited.

## External development tools and research

These tools support the development and understanding of Journey. They are not required for the public prototype to run, and their inclusion here does not imply that their software, model weights or services are bundled, incorporated or endorsed.

| Project | Relationship to Journey | Attribution |
| --- | --- | --- |
| [Graphify](https://github.com/Graphify-Labs/graphify) | Version 0.9.140 was used in an isolated, code-only evaluation of Journey's public source at commit `22c9ba62`. It generated a navigable dependency graph and reports; no model credentials were used. Revision-history behavior was verified separately on a synthetic fixture. No Graphify code was integrated into Journey. | Safi Shamsi and Graphify contributors; [Apache-2.0 license](https://github.com/Graphify-Labs/graphify/blob/v8/LICENSE), [NOTICE](https://github.com/Graphify-Labs/graphify/blob/v8/NOTICE), and [retained MIT terms](https://github.com/Graphify-Labs/graphify/blob/v8/LICENSE-MIT) for applicable prior contributions. |
| [OpenAI ChatGPT](https://chatgpt.com/) and [Codex](https://openai.com/codex/) | AI-assisted design discussions, implementation, testing, critique and continuity coordination. | OpenAI; external services, not Journey runtime dependencies. |
| [Anthropic Claude](https://claude.com/) | AI-assisted development and review contributions documented in the [project walkthrough](docs/PROJECT_WALKTHROUGH.md). | Anthropic; external service, not a Journey runtime dependency. |
| [Ollama](https://github.com/ollama/ollama) and model developers | Local inference experiments during development, including Gemma, Phi and Qwen model families. Not a requirement of the public prototype. | Ollama contributors ([MIT license](https://github.com/ollama/ollama/blob/main/LICENSE)); Google, Microsoft and Qwen model contributors, respectively. Model weights have separate version-specific terms; no model weights are included in this repository. |
| [Git](https://git-scm.com/) and [GitHub](https://github.com/) | Version history, source publication and collaboration. | Git contributors; GitHub. External development infrastructure. |
| Microsoft Windows and [PowerShell](https://github.com/PowerShell/PowerShell) | Development and test platform, native file operations and command-line workflows. | Microsoft and PowerShell contributors. Platform dependencies and tools are acquired separately. |

### Research references, not adopted dependencies

Thank you to the maintainers of the following projects whose public work informed the January 2027 development-tool review. This is a record of research and potential reuse, not a claim that their code or skills have been installed, copied or incorporated into Journey.

- [RTK](https://github.com/rtk-ai/rtk): candidate for a measured terminal-output compression evaluation.
- [Ponytail](https://github.com/DietrichGebert/ponytail) and [Karpathy-inspired guidelines](https://github.com/multica-ai/andrej-karpathy-skills): references for proportionate, focused implementation. The latter is a community work inspired by Andrej Karpathy's observations.
- [Matt Pocock's Skills](https://github.com/mattpocock/skills) and [Addy Osmani's Agent Skills](https://github.com/addyosmani/agent-skills): references for engineering practices, handoffs and accessibility verification.
- [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md), [Orca](https://github.com/stablyai/orca), [gstack](https://github.com/garrytan/gstack) and [HyperFrames](https://github.com/heygen-com/hyperframes): reviewed for possible future design, development or communication uses; not adopted at this time.

## Release and contribution requirements

When publishing a new source snapshot or distributable package, reconcile direct and transitive dependencies against the exact build, identify copied or adapted material and assets, retain original notices, and include the applicable upstream license texts and required acknowledgments for what is redistributed. A link to a license alone is not a substitute for required notices in a distribution.

Record the upstream source, version or commit, role, license, and required notices for new dependencies or reused material. Document uncertain provenance before distribution, and distinguish external tools from bundled components.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the reuse and provenance expectations, and [README.md](README.md#authors-and-acknowledgments) for Journey's authorship and AI-assisted development acknowledgment.
