---
tags:
  - architecture
  - reference
created: 2026-12-30
---
# Cluster Metadata Publishing Pipeline

## Executive Summary

[ddoghq/dd-source](https://github.com/ddoghq/dd-source) exports cluster YAML snapshots as OCI blobs via [`export_cluster_metadata`](https://github.com/ddoghq/dd-source/blob/main/domains/infra/clusters/export.bzl#L18-L42). Downstream repositories consume those blobs with [`cluster_blob_pull`](https://github.com/ddoghq/bazel-rules/blob/main/rules/cluster_pull.bzl#L10-L35) instead of reading cluster configs directly.

```mermaid
flowchart LR
    A[dd-source<br/>cluster YAML] --> B[export_cluster_metadata<br/>Bazel rule]
    B --> C[OCI Registry<br/>versioned blob]
    C --> D[cluster_blob_pull<br/>consumer repos]
```

## Key Findings

- **Single publisher:** Only [`schedule_export`](https://github.com/ddoghq/dd-source/blob/main/domains/infra/clusters/schedule.go#L44-L68) pushes new OCI tags on merge to `main`.
- **Two consumer patterns:** Go services pin a tag in `WORKSPACE`, while Helm charts resolve the latest tag through [`resolve_cluster_tag`](https://github.com/ddoghq/helm-tooling/blob/main/cmd/resolve.go#L22-L39).
- **Recent schema change:** [PR #115869](https://github.com/ddoghq/dd-source/pull/115869) renamed `cluster_id` to `installation_name` (breaking unpinned consumers).

## Pipeline Overview

| Stage | Owner | Entry Point | Output |
| --- | --- | --- | --- |
| Snapshot | Core Infra | [`schedule_export`](https://github.com/ddoghq/dd-source/blob/main/domains/infra/clusters/schedule.go#L44-L68) | Normalized YAML bundle |
| Package | Build Platform | [`export_cluster_metadata`](https://github.com/ddoghq/dd-source/blob/main/domains/infra/clusters/export.bzl#L18-L42) | OCI blob + digest |
| Consume | Service Teams | [`cluster_blob_pull`](https://github.com/ddoghq/bazel-rules/blob/main/rules/cluster_pull.bzl#L10-L35) | Local Bazel target |

## Open Questions

- Should Helm consumers move to pinned digests, or keep floating `main` tags?
- Are any legacy repos still reading the deprecated `cluster_id` field?

## Sources

- [ddoghq/dd-source](https://github.com/ddoghq/dd-source) — [`export.bzl`](https://github.com/ddoghq/dd-source/blob/main/domains/infra/clusters/export.bzl#L18-L42), [`schedule.go`](https://github.com/ddoghq/dd-source/blob/main/domains/infra/clusters/schedule.go#L44-L68), [PR #115869](https://github.com/ddoghq/dd-source/pull/115869)
- [ddoghq/bazel-rules](https://github.com/ddoghq/bazel-rules) — [`cluster_pull.bzl`](https://github.com/ddoghq/bazel-rules/blob/main/rules/cluster_pull.bzl#L10-L35)
- [ddoghq/helm-tooling](https://github.com/ddoghq/helm-tooling) — [`resolve.go`](https://github.com/ddoghq/helm-tooling/blob/main/cmd/resolve.go#L22-L39)

<details>
<summary>Provenance</summary>

- Inspected `dd-source@35dc2b4414eeaacb786fa2a10057efa94ee3c3b4` on 2026-12-30.

</details>
