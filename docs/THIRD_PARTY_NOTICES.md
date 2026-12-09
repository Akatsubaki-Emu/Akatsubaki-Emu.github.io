---
id: third-party-notices
title: "Third-party notices"
---

# Third-party notices

## UTM (reference implementation)

Akatsubaki Emu's QEMU integration references and adapts lifecycle and launcher patterns from UTM:

- Project: https://github.com/utmapp/UTM
- Relevant reference files: `Services/UTMQemuSystem.m`, `Configuration/UTMQemuConfiguration+Arguments.swift`, and `QEMULauncher/Bootstrap.c`
- License for those UTM source files: Apache License 2.0
- Copyright notice: Copyright © 2020–2022 osy and UTM contributors.

The Apache License 2.0 text is available at https://www.apache.org/licenses/LICENSE-2.0. Adapted source retains an attribution comment in `iSteam/QEMUNativeBridge.c`.

## QEMU

QEMU is a separate upstream project: https://gitlab.com/qemu-project/qemu. Its project-level license is generally GNU GPL version 2 or later, with components and dependencies potentially carrying different licenses. Before shipping a QEMU build, record the exact source revision, applied UTM patches, configure options, linked dependencies, and all applicable notices. Do not assume this notice alone satisfies redistribution requirements for a compiled runtime.


## Upstream component and edition boundaries

This project does not bundle every component named in the architecture roadmap. The [extended architecture plan](architecture-plan.md), section 15, is the maintained component-by-component inventory; the [canonical standard-edition dependency matrix](https://github.com/Akatsubaki-Emu/Akatsubaki-Emu/blob/main/docs/GPL2_COMPATIBLE_UPSTREAM_COMPONENTS.md) and [Akatsubaki Plus plan](https://github.com/Akatsubaki-Emu/akatsubaki-plus/blob/main/docs/plan.md) contain the more detailed screening lists.

| Routing | Examples from the current screening | Boundary |
|---|---|---|
| Standard-edition candidates | Clean MIT FEXCore baseline, Box64, audited QEMU GPL-2-compatible closure, Wine, DXVK, VKD3D-Proton, SDL2/3, selected ANGLE files, virglrenderer, Zydis and compatible Mesa files | Candidate status only. Pin exact revisions and audit every selected file, patch, submodule, linked dependency and required notice. LGPL components require their applicable compliance/relinking provisions. |
| Akatsubaki Plus evaluation | Madeira-modified FEXCore and D3D12 changes; MoltenVK; SPIRV-Cross/Tools; OpenXR SDK; a32rt; ADB; OpenCV; MediaPipe; DroidDeck/iDeck and selected GPL-3-family XR/controller/deck projects | Separate GPL-3.0-or-later Plus evaluation. Apache-2.0 and GPL-3.x components are not admitted to the GPL-2.0-only host by placing them in a plugin or separate repository. A combined Plus release may inherit GPL-3.0-only terms from GPL-3.0-only material. |
| External-only / excluded by default | Steam client, Steamworks and commercial games; StikDebug (AGPL-3.0-only); StikJIT (MPL-2.0 handoff/reference); Android-only WinNative/Bannerlator; Linux-only Turnip/uruntime | User-provided or external tools only unless a separate exact-file, platform and licence review approves another use. AGPL remains excluded absent explicit owner acceptance. |

**Important:** licence-family labels are screening aids, not legal approval. iOS/Darwin support, Apple GPU APIs, no-JIT execution, 16 KiB host-page behavior, signing, dependency closure, performance and physical-device acceptance are independent engineering gates. No candidate in this table should be presented as an integrated or working backend without source, build and end-to-end evidence.
