---
id: third-party-notices
title: "Third-party notices"
---

# Third-party notices

## Project edition licences

- **Akatsubaki Emu (standalone host):** project-authored software, source, build/test code, project configuration and documentation are licensed under **GNU GPL-2.0-only**, subject to the file-level third-party and reserved-brand classifications in the canonical repository's `.reuse/dep5`.
- **Akatsubaki Plus:** original Plus project code is licensed under **GNU GPL-3.0-or-later**. This separate project licence does not change the standalone host's GPL-2.0-only licence.
- **Third-party material:** each upstream component retains its own licence, copyright, patent and redistribution terms. Neither project licence relicenses upstream code.
- A separate repository, plugin boundary or `.akatsubakiPI` archive does not by itself make an otherwise incompatible combined distribution compatible. Review the exact source, linking and distribution model before bundling or shipping components.

The project licences and edition-routing descriptions are not blanket legal approval for any candidate integration. The [canonical application licence](https://github.com/Akatsubaki-Emu/Akatsubaki-Emu/blob/main/LICENSE), [application third-party notices](https://github.com/Akatsubaki-Emu/Akatsubaki-Emu/blob/main/THIRD_PARTY_NOTICES.md), and [Akatsubaki Plus licence](https://github.com/Akatsubaki-Emu/akatsubaki-plus/blob/main/LICENSE) are the source of truth.

## UTM (build integration and reference)

UTM is an upstream QEMU integration and build-system input, not the licence for the entire Akatsubaki Emu application:

- Project: https://github.com/utmapp/UTM
- Reviewed UTM release: 5.0.9, commit `3d4b8d8cb1ce93a8b1a9610695c12487685f0c15`
- UTM repository-level licence: Apache License 2.0, applicable to UTM-authored material covered by that licence.
- UTM's iOS archives are intermediate build inputs. The app extracts the QEMU runtime and required dependency frameworks/firmware; it does not bundle UTM's Swift UI wrapper.
- The app-side `iSteam/QEMUNativeBridge.c` is an independently authored adapter based on the exported QEMU lifecycle ABI and Akatsubaki's own C interface. It contains no UTM source and is classified GPL-2.0-only in the application repository's `.reuse/dep5`.

**Correction:** an earlier version of this page incorrectly described the QEMU bridge as adapted UTM source and attributed an UTM source comment to it. That statement is withdrawn. Do not attribute UTM copyright to the independently authored bridge. UTM build scripts, patch inputs, submodules and linked dependencies remain separately licensed inputs and must retain their own notices and provenance. A clean bridge does not establish compatibility of the final QEMU runtime or combined application.

The Apache License 2.0 text is available at https://www.apache.org/licenses/LICENSE-2.0. Preserve the applicable UTM notices and licence text whenever UTM-covered material is redistributed.

## QEMU

QEMU is a separate upstream project: https://gitlab.com/qemu-project/qemu.

QEMU's root README states that QEMU as a whole is released under GNU GPL version 2. Its `LICENSE` describes file-level notices, including a GPL-2.0-or-later default for unannotated files and separately licensed files; TCG includes BSD-, MIT- and other separately licensed components. Do not infer the licence of every linked object from the root README alone.

Before distributing a QEMU runtime, record the exact source revision, every applied UTM/QEMU patch, configure options, linked objects and dependencies, corresponding source/build instructions, and all applicable notices. The owner-confirmed QEMU/UTM licensing issue was recorded as **RESOLVED on 2026-12-02**; that decision does not replace the separate exact-source, dependency-closure, corresponding-source, package-notice and release checks. Do not repeat the historical issue as an unresolved blocker, and do not infer that a particular runtime artifact has passed those separate checks.

## Upstream component and edition boundaries

This project does not bundle every component named in the architecture roadmap. The [extended architecture plan](architecture-plan.md), section 15, is the maintained component-by-component inventory; the [canonical standard-edition dependency matrix](https://github.com/Akatsubaki-Emu/Akatsubaki-Emu/blob/main/docs/GPL2_COMPATIBLE_UPSTREAM_COMPONENTS.md) and [Akatsubaki Plus plan](https://github.com/Akatsubaki-Emu/akatsubaki-plus/blob/main/docs/plan.md) contain the more detailed screening lists.

| Routing | Examples from the current screening | Boundary |
|---|---|---|
| Standard-edition candidates | Clean MIT FEXCore baseline, Box64, audited QEMU GPL-2-compatible closure, Wine, DXVK, D7VK, VKD3D-Proton, SDL2/3, selected ANGLE files, virglrenderer, Zydis, compatible Mesa files, DXMT/Mullion research, compatible glslang files, SPIRV-Headers, Vulkan-Headers MIT option, Wayland and libxkbcommon | Candidate status only. Pin exact revisions and audit every selected file, patch, submodule, linked dependency and required notice. LGPL components require their applicable compliance/relinking provisions. DXMT/Mullion are macOS-oriented research, not an iOS backend. |
| Akatsubaki Plus evaluation | Madeira-modified FEXCore and D3D12 changes; MoltenVK; SPIRV-Cross/Tools; Vulkan-Loader, shaderc, Vulkan-ValidationLayers and Vulkan-Tools (Apache-2.0); OpenXR SDK; a32rt; ADB; OpenCV; MediaPipe; DroidDeck/iDeck and selected GPL-3-family XR/controller/deck projects | Separate GPL-3.0-or-later Plus evaluation. Apache-2.0 and GPL-3.x components are not admitted to the GPL-2.0-only host by placing them in a plugin or separate repository. A combined Plus release may inherit GPL-3.0-only terms from GPL-3.0-only material. |
| External-only / excluded by default | Steam client, Steamworks and commercial games; StikDebug (AGPL-3.0-only); StikJIT (MPL-2.0 handoff/reference); Android-only WinNative/Bannerlator; Linux-only Turnip/uruntime | User-provided or external tools only unless a separate exact-file, platform and licence review approves another use. AGPL remains excluded absent explicit owner acceptance. |

**Important:** licence-family labels are screening aids, not legal approval. iOS/Darwin support, Apple GPU APIs, no-JIT execution, 16 KiB host-page behavior, signing, dependency closure, performance and physical-device acceptance are independent engineering gates. No candidate in this table should be presented as an integrated or working backend without source, build and end-to-end evidence.
