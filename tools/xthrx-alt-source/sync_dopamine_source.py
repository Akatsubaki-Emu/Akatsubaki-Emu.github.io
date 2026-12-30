#!/usr/bin/env python3
"""Generate a validated Dopamine AltStore feed entry from the latest upstream release."""
import hashlib
import json
import plistlib
import re
import zipfile
from io import BytesIO
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent
RELEASE_API = "https://api.github.com/repos/opa334/Dopamine/releases/latest"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "Xthrx-AltSource-Dopamine-Sync/1.0",
}
TIMEOUT = (10, 60)
MAX_IPA_BYTES = 250 * 1024 * 1024


def main():
    response = requests.get(RELEASE_API, headers=HEADERS, timeout=(5, 20))
    response.raise_for_status()
    release = response.json()
    if release.get("draft") or release.get("prerelease"):
        raise ValueError("Latest Dopamine release is not a stable published release")

    tag = str(release.get("tag_name") or "").strip()
    version = tag.removeprefix("v")
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+){1,3}", version):
        raise ValueError(f"Unexpected Dopamine release version: {tag!r}")

    asset = next(
        (item for item in release.get("assets", []) if item.get("name") == "Dopamine.ipa"),
        None,
    )
    if not asset:
        raise ValueError("Latest Dopamine release does not contain Dopamine.ipa")

    download_url = asset.get("browser_download_url", "")
    expected_prefix = f"https://github.com/opa334/Dopamine/releases/download/{tag}/"
    if not download_url.startswith(expected_prefix) or not download_url.endswith("/Dopamine.ipa"):
        raise ValueError("Dopamine IPA URL does not match the official release asset")

    ipa_response = requests.get(download_url, headers=HEADERS, timeout=TIMEOUT)
    ipa_response.raise_for_status()
    payload = ipa_response.content
    if not payload or len(payload) > MAX_IPA_BYTES:
        raise ValueError("Downloaded Dopamine IPA is empty or exceeds the size limit")

    digest = hashlib.sha256(payload).hexdigest()
    upstream_digest = str(asset.get("digest") or "")
    if upstream_digest.startswith("sha256:") and digest != upstream_digest.split(":", 1)[1].lower():
        raise ValueError("Downloaded Dopamine IPA SHA-256 does not match GitHub release metadata")

    with zipfile.ZipFile(BytesIO(payload)) as archive:
        candidates = [
            name for name in archive.namelist()
            if re.fullmatch(r"Payload/[^/]+\.app/Info\.plist", name)
        ]
        if len(candidates) != 1:
            raise ValueError(f"Expected one application Info.plist in IPA, found {len(candidates)}")
        info = plistlib.loads(archive.read(candidates[0]))

    bundle_id = info.get("CFBundleIdentifier")
    if not isinstance(bundle_id, str) or not bundle_id:
        raise ValueError("Dopamine IPA has no CFBundleIdentifier")
    ipa_version = str(info.get("CFBundleShortVersionString") or version)
    if ipa_version != version:
        raise ValueError(f"IPA version {ipa_version} does not match release tag {version}")

    published = release.get("published_at") or release.get("created_at")
    if not published:
        raise ValueError("Dopamine release has no publication timestamp")

    app = {
        "name": "Dopamine",
        "bundleIdentifier": bundle_id,
        "developerName": "OPA334",
        "subtitle": "Rootless iOS jailbreak",
        "localizedDescription": (
            "Dopamine is a semi-untethered jailbreak for supported iOS and iPadOS versions. "
            "Compatibility depends on device model and OS version. Review the upstream release "
            "notes and compatibility information before installation."
        ),
        "category": "utilities",
        "versions": [{
            "version": version,
            "buildVersion": str(info.get("CFBundleVersion") or version),
            "date": published,
            "downloadURL": download_url,
            "size": len(payload),
            "sha256": digest,
            "localizedDescription": f"Dopamine {version} official upstream release.",
            **({"minOSVersion": str(info["MinimumOSVersion"])} if info.get("MinimumOSVersion") else {}),
        }],
    }

    output = ROOT / "generated" / "dopamine.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"name": "Dopamine (official)", "apps": [app]}, indent=2) + "\n", encoding="utf-8")
    print(f"Validated Dopamine {version}: {bundle_id}, {len(payload)} bytes, SHA-256 {digest}")


if __name__ == "__main__":
    main()
