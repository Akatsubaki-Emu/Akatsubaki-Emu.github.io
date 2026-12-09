---
id: arm64e-optional-plugin
title: "ARM64e capability plugin"
description: "Optional pointer-authentication diagnostics without making the standalone host app depend on ARM64e."
---

# ARM64e capability plugin

<small>Status: **PROPOSED — NOT IMPLEMENTED**</small>

## Keep the host application standalone

Akatsubaki Emu and Kenran Butō remain a standalone application and execution core. The standard `arm64` host build must continue to import and run its supported guests without Akatsubaki Plus, without this plugin, and without an ARM64e-specific runtime.

The ARM64e work is scoped to an optional **Akatsubaki Plus** capability plugin. It is an extension to the product, not a replacement for the emulator core and not a required runtime dependency.

## Architecture is not the same as hardware capability

The current generated app configuration in the canonical source repository sets `ARCHS: arm64` in `project.yml`. The current app is therefore built for the standard iOS `arm64` ABI; it does not currently build or distribute an `arm64e` application slice.

Some Apple silicon devices implement pointer-authentication features. That hardware capability does not automatically make a third-party app an ARM64e process, change its ABI, or authorise a separately downloaded ARM64e binary. Keep these concepts separate:

- **ARM64/AArch64:** the current host application architecture and ABI target.
- **ARM64e/PAC:** Apple-specific ABI and pointer-authentication considerations that require compatible compiler, linker, signing and runtime support.
- **Kenran Butō translation:** x86-64 guest instruction interpretation and optional ARM64 host-code generation; this is a separate concern from the host app's ABI.

## Proposed plugin responsibilities

The optional plugin may:

- report the host architecture and capabilities explicitly exposed by the signed host application;
- provide PAC-aware compatibility diagnostics and explain unavailable capabilities;
- expose declarative settings for supported host APIs or optimisations already compiled into the host app;
- provide version and compatibility metadata through the versioned plugin bridge.

The plugin must **not**:

- convert the running process from `arm64` to `arm64e`;
- add a new executable architecture slice after installation;
- download, inject, patch or execute native code;
- bypass Apple's code-signing, executable-memory or distribution restrictions;
- make the interpreter, standard ARM64 path or base app depend on Akatsubaki Plus.

Any PAC-aware native implementation must be compiled and linked into a compatible, Apple-signed host release. The plugin can only negotiate and configure a host API that the signed application already provides.

## Package and activation status

The proposed package format is `.akatsubakiPI`, a ZIP archive with a versioned manifest. The base app's existing importer currently keeps imported packages quarantined and inactive; full extraction, capability negotiation and runtime activation are not complete. This page describes a design boundary, not an installable plugin.

## Acceptance criteria

Before this plugin can be called implemented:

1. The host build reports its architecture and PAC-related capabilities using a documented, versioned API.
2. The base app passes all existing guest tests with the plugin absent.
3. An optional plugin can only request capabilities explicitly supported by the host.
4. Invalid, outdated or over-privileged manifests fail closed.
5. No package payload is dynamically executed; native PAC-aware code is included only in a reviewed signed host build.
6. Unsupported capabilities fall back to the existing ARM64 interpreter/AOT route without changing guest semantics.
7. Build, ABI, signing and physical-device tests are recorded separately. A simulator or hosted ARM64 test is not physical iPad acceptance.

## Related documentation

- [Compatibility and feature status](/docs/compatibility)
- [Kenran Butō hybrid architecture](/docs/hybrid-runtime-architecture)
- [Akatsubaki Plus integration plan](https://github.com/Akatsubaki-Emu/akatsubaki-plus/blob/main/docs/plan.md)
- [Akatsubaki Emu source and README](https://github.com/Akatsubaki-Emu/Akatsubaki-Emu)
