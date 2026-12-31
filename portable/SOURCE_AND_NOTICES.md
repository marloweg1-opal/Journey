# Source and notices

Journey is distributed under the [Mozilla Public License 2.0](LICENSE). Copyright and existing project attribution follow the public Journey repository. Git ancestry and the reviewed source identifiers below identify the transferred material.

| Candidate file | Journey source and adaptation |
| --- | --- |
| request_boundary.py | core/navigator_request_boundary.py, byte-for-byte copy. |
| read_guard.py | core/read_guard.py, connection-based source holds retained. The installed machine's control-store resolver was omitted. |
| windows.py | Selected native account, ACL, and path pinning primitives from core/runtime_native.py and core/windows_file_metadata.py, and a scoped confirmation adapted from core/stewardship_mission.py. Portability adds fixed NTFS eligibility, path identity, and a separate control directory. |
| reviews.py | A bounded observation and persistent one-use flow adapted from the existing patterns in core/atlas_pilot.py, core/folder_evidence.py and core/discovery_approval.py. Installed scopes and stored decisions are excluded. |
| navigator.py and web files | Portable entry point and interface for the transferred review. |

Public comparison base: `732cf9ba5d4bd9ba490445cea424dd4620e122c3`. Reviewed installed source set: `31e3bbde344f9a30a5f7e2de9bedc992771d317903a67ba5d4772c0c27f5f3e2`. These refer to different source trees. Project history and outstanding phase conditions are recorded in [Issue 15](https://github.com/marloweg1-opal/Journey/issues/15) and [the Phase 3 review](https://github.com/marloweg1-opal/Journey/issues/7).

The source package contains Python and browser-native HTML, CSS, and JavaScript. The runtime requires the separately installed Python standard library, including its SQLite support, and Windows system APIs. It bundles no interpreter, packages, fonts, vendor code, assets, or browser. Python, its bundled SQLite, Windows, and the browser remain covered by their respective distributors’ notices. The existing public prototype has separate dependency and asset notices. Its Pillow dependency and assets are outside this package. Browser automation and any tools used to verify the candidate are development tools and are outside the package.
