# Rollout plan

## Reviewed release flow

1. Land reviewed chart/RGD/pack/contracts and coordinated consumers only after all six ordinary PR workflows pass at the exact head, including hosted stack-lifecycle and kind-less component evidence. Ordinary Work/PR runs create no tags, Releases, channels, or GHCR artifacts. Install/upgrade convergence is not deployed readiness.
2. Native release-please opens or updates one aggregate Release PR on `main`. That PR receives ordinary branch protection and PR CI. There is no filtered component dispatch, Release-PR reconciliation, derived-check/ruleset introspection, or repair/edge/rehearsal path.
3. Independent review and separate owner merge authorization gate the Release PR. Its merge triggers the thin release caller at the exact merge SHA. The producer's `release` environment is the single publication approval; every selected untagged component builds in parallel, receives an immutable digest, keyless cosign signature, and native SLSA provenance, and ordinary tags/Releases are finalized last.
4. After an explicitly approved release, independent admission verifies the exact OCI digest, cosign signature, native SLSA provenance, and its own environment policy. Record the chart, stack package, observability pack, and suite identities. Historical artifacts and failed runs remain immutable; recovery uses the same reviewed source under a new ordinary release approval.

## Staged rollout

5. Use a non-production staged or canary target. Deploy central/local/client topology through the KRO/RGD → reviewed baseline PR → ArgoCD path, with platform CODEOWNERS, policy/resource limits, and target grants. The renderer/multi-repo Phase 3 gate must be independently confirmed first.
6. Verify Mimir, Alertmanager, Grafana, Loki, Alloy, kube-state-metrics, node-exporter, kubelet, and configured control-plane coverage. Confirm no Prometheus server is installed.
7. Run the approved read-only suite against the existing companion and confirm folder/dashboard/datasource/rule evidence, outbound reporting, and readiness-gated links. No install adapter or direct Grafana call is allowed.
8. Review canary evidence and operational limits before any further promotion. Production central-baseline changes and production sync require separate explicit owner/platform approval; this document does not grant it.

Rollback uses a reviewed GitOps revert to compatible exact pins. A failed verification never automatically rolls back or mutates the application. Report any not-run stage/prod or production evidence explicitly.
