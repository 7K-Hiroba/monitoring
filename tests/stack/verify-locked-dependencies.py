#!/usr/bin/env python3
"""Verify all locked chart dependencies and reviewed archive/OCI bytes."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Callable

import yaml

DEPENDENCIES = {
    "mimir-distributed": {"version": "6.2.2", "repository": "oci://ghcr.io/grafana/helm-charts"},
    "grafana": {"version": "14.5.0", "repository": "oci://ghcr.io/grafana-community/helm-charts"},
    "loki": {"version": "7.7.0", "repository": "oci://ghcr.io/grafana/helm-charts"},
    "alloy": {"version": "1.16.0", "repository": "oci://ghcr.io/grafana/helm-charts"},
    "kube-state-metrics": {"version": "9.0.1", "repository": "oci://ghcr.io/prometheus-community/charts"},
    "prometheus-node-exporter": {"version": "5.2.0", "repository": "oci://ghcr.io/prometheus-community/charts"},
}
ARCHIVE_CONTRACTS = {
    "mimir-distributed": {
        "sha256": "1bdf72185d42edc4a68589247011cb8c26dcde928f3878e07d6631868d151a52",
        "oci": "oci://ghcr.io/grafana/helm-charts/mimir-distributed@sha256:45107a5f1a17f080791834fb1e90d9d5d6b32802506ca9960e6103001bcacf4b",
    },
    "grafana": {
        "sha256": "e243e77eba1bf3078e6adc0979d694c0e00b998e07875cfb7800a7f5fb69c245",
        "oci": "oci://ghcr.io/grafana-community/helm-charts/grafana@sha256:ed4f62a8132a3cae18ef7db5ea1e727e08d2e1fdd87f24819dcf9d7b267f3b0c",
    },
    "loki": {
        "sha256": "174c803546f65879a5b4dac60d2780621fd69bc790c1e66de936046e43ccbc43",
        "oci": "oci://ghcr.io/grafana/helm-charts/loki@sha256:8d708161a019689e331fd04769e2b4232d01fbb7f627551bd63d6b89438a3aba",
    },
    "alloy": {
        "sha256": "efb95c875245af3c73a93b50331dfcece7cd573d5f788d934748a741c9c1747a",
        "oci": "oci://ghcr.io/grafana/helm-charts/alloy@sha256:b55a879497d59b66b65c9147d1e4fe3d25f93e18aff046bdf014fbcf8871ea87",
    },
    "kube-state-metrics": {
        "sha256": "1a06f8bb44c545ade532f26ed11d8ae84753220e8c02e93c129618d9157420a5",
        "oci": "oci://ghcr.io/prometheus-community/charts/kube-state-metrics@sha256:eaa4f3a6747db7e678480ff6224194931b26efa439b1e23111da6e742900b558",
    },
    "prometheus-node-exporter": {
        "sha256": "1c08ea060090d5d84659af7f2813fea9040a153daa72843655228c55c117362e",
        "oci": "oci://ghcr.io/prometheus-community/charts/prometheus-node-exporter@sha256:4422191e9ffe05a2181a5cf64f3f203baaa65a6898f87247d9d0e0bb2a331154",
    },
}


def dependencies(document: dict, source: str) -> dict[str, dict]:
    entries = document.get("dependencies")
    if not isinstance(entries, list) or any(not isinstance(entry, dict) for entry in entries):
        raise ValueError(f"{source} dependencies must be a list of mappings")
    result = {entry.get("name"): entry for entry in entries}
    if len(result) != len(entries) or set(result) != set(DEPENDENCIES):
        raise ValueError(f"{source} dependency set mismatch")
    return result


def validate_metadata(chart_dir: Path) -> None:
    chart = yaml.safe_load((chart_dir / "Chart.yaml").read_text())
    lock = yaml.safe_load((chart_dir / "Chart.lock").read_text())
    if not isinstance(chart, dict) or not isinstance(lock, dict):
        raise ValueError("chart metadata must be mappings")
    for source, document in (("Chart.yaml", chart), ("Chart.lock", lock)):
        actual = dependencies(document, source)
        for name, expected in DEPENDENCIES.items():
            entry = actual[name]
            for field in ("version", "repository"):
                if entry.get(field) != expected[field]:
                    raise ValueError(
                        f"{source} {name} dependency {field} mismatch: "
                        f"{entry.get(field)!r} != {expected[field]!r}"
                    )
    digest = lock.get("digest")
    if not isinstance(digest, str) or not digest.startswith("sha256:") or len(digest) != 71:
        raise ValueError("Chart.lock metadata digest is missing or malformed")


def helm_puller(helm: str) -> Callable[[str, Path], Path]:
    def pull(reference: str, destination: Path) -> Path:
        result = subprocess.run(
            [helm, "pull", reference, "--destination", str(destination)],
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            detail = (result.stderr or result.stdout).strip()
            raise ValueError(f"digest-pinned OCI pull failed for {reference}: {detail}")
        archives = sorted(destination.glob("*.tgz"))
        if len(archives) != 1:
            raise ValueError(f"digest-pinned OCI pull did not produce exactly one archive: {reference}")
        return archives[0]

    return pull


def verify_locked_archives(chart_dir: Path, puller: Callable[[str, Path], Path]) -> list[dict]:
    validate_metadata(chart_dir)
    receipts = []
    for name, contract in ARCHIVE_CONTRACTS.items():
        archive = chart_dir / "charts" / f"{name}-{DEPENDENCIES[name]['version']}.tgz"
        if not archive.is_file() or archive.is_symlink():
            raise ValueError(f"missing locked archive: {archive}")
        content = archive.read_bytes()
        archive_sha256 = hashlib.sha256(content).hexdigest()
        if archive_sha256 != contract["sha256"]:
            raise ValueError(
                f"{name} archive SHA-256 mismatch: {archive_sha256} != {contract['sha256']}"
            )
        with tempfile.TemporaryDirectory(prefix=f"hiroba-{name}-oci-") as temporary:
            pulled = Path(puller(contract["oci"], Path(temporary)))
            if not pulled.is_file() or pulled.is_symlink():
                raise ValueError(f"missing digest-pinned OCI archive for {name}")
            pulled_content = pulled.read_bytes()
        if pulled_content != content or hashlib.sha256(pulled_content).hexdigest() != contract["sha256"]:
            raise ValueError(f"{name} digest-pinned OCI bytes differ from the reviewed archive")
        repository, digest = contract["oci"].split("@", 1)
        receipts.append({
            "name": name,
            "version": DEPENDENCIES[name]["version"],
            "archiveSha256": archive_sha256,
            "bytes": len(content),
            "ociRepository": repository,
            "ociDigest": digest,
            "ociLayerDigest": "sha256:" + archive_sha256,
            "byteIdentical": True,
        })
    return receipts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chart", type=Path, required=True)
    parser.add_argument("--helm", default="helm")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        lock = yaml.safe_load((args.chart / "Chart.lock").read_text())
        receipts = verify_locked_archives(args.chart, helm_puller(args.helm))
        result = {
            "schema": "inari.dependency-archive-verification.v1",
            "status": "passed",
            "lockMetadataDigest": lock["digest"],
            "receipts": receipts,
        }
        encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(encoded)
        print(encoded, end="")
        return 0
    except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as error:
        print(f"locked dependency verification failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
