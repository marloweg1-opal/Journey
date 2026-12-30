# Third-party credits and notices

Last reviewed: December 30, 2026 — public source snapshot, not a complete inventory of an installed development environment.

We recognize the people and projects whose work makes Journey possible. Journey's [MPL 2.0 license](LICENSE) applies to its own covered source, not automatically to separate dependencies, software or assets.

| Project | Relationship to Journey | Upstream license and attribution |
| --- | --- | --- |
| [Python](https://www.python.org/) | Runtime and standard library | Python Software Foundation and Python contributors; [Python licenses and notices](https://docs.python.org/3/license.html). |
| [SQLite](https://sqlite.org/) | Local durable data storage, via Python's SQLite interface | SQLite authors and contributors; the core SQLite library is [public domain](https://sqlite.org/copyright.html). |
| [Pillow / PIL](https://python-pillow.org/) | Declared Python dependency for the asset pipeline and structural image validation; currently `Pillow>=10,<13` in [requirements.txt](requirements.txt) | PIL: Secret Labs AB, Fredrik Lundh and contributors. Pillow: Jeffrey A. Clark and contributors. See [10.0.0 LICENSE](https://github.com/python-pillow/Pillow/blob/10.0.0/LICENSE), [11.0.0 LICENSE](https://github.com/python-pillow/Pillow/blob/11.0.0/LICENSE), and [12.0.0 LICENSE](https://github.com/python-pillow/Pillow/blob/12.0.0/LICENSE); upstream describes the historical permission license as HPND in earlier versions and MIT-CMU in later wording. The applicable notice is the one accompanying the actual version used. |
| [Rainmeter](https://github.com/rainmeter/rainmeter) | Optional external Windows widget host; Journey contains [skin/launcher configuration](rainmeter/README.md) | Rainmeter Team and contributors; [GNU GPL v2](https://github.com/rainmeter/rainmeter/blob/master/LICENSE) applies to upstream Rainmeter. Its presence as an integration does not imply that Rainmeter itself is bundled or that Journey's code is relicensed. |

The public requirements file declares Pillow; it is not a lockfile or an inventory of every transitive component. These credits identify the known foundation and public integration, not a claim that all versions, imported snippets, assets, or separately installed development tools have been exhaustively audited.

## Release and contribution requirements

When publishing a new source snapshot or distributable package, reconcile direct and transitive dependencies against the exact build, identify copied or adapted material and assets, retain original notices, and include the applicable upstream license texts and required acknowledgments for what is redistributed. A link to a license alone is not a substitute for required notices in a distribution.

Record the upstream source, version or commit, role, license, and required notices for new dependencies or reused material. Document uncertain provenance before distribution, and distinguish external tools from bundled components.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the reuse and provenance expectations, and [README.md](README.md#authors-and-acknowledgments) for Journey's authorship and AI-assisted development acknowledgment.
