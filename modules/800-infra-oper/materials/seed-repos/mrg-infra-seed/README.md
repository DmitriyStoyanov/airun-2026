# mrg-infra-seed

Seed Terraform module for the **Meridian Retail Group (MRG) platform** IaC kata series.
Used in Deep katas K 8.D.6 (patch-and-release agent) and K 8.D.7 (two-gate IaC-audit agent).

## Contents

| File | Purpose |
|---|---|
| `versions.tf` | Provider pins — AWS `~> 5.31`, Kubernetes `~> 2.27` |
| `variables.tf` | Input variables |
| `network.tf` | Platform ingress security group and rules |
| `eks-workers.tf` | EKS worker security group, rules, and the `recommendation-api` Deployment |
| `rds-access.tf` | RDS ingress rules and the backup S3 bucket |
| `CHANGELOG-aws-provider.md` | Excerpted AWS provider release notes for 5.31–5.40 |

## Intentional defects

This module is **not production-ready**. It is seeded with three plan-clean defects
that `terraform plan` accepts without error — the same defects the kata series
gates against:

1. **`network.tf`** — `aws_security_group_rule.allow_ssh_admin` is open to
   `0.0.0.0/0` on port 22. Caught by Checkov `CKV_AWS_25`.
2. **`rds-access.tf`** — `aws_s3_bucket.rds_backups` has no matching
   `aws_s3_bucket_public_access_block`. Caught by Checkov `CKV_AWS_53` /
   `CKV2_AWS_6`.
3. **`eks-workers.tf`** — `kubernetes_deployment.recommendation_api` carries no
   `resources` block (CPU and memory unbounded) and a fabricated annotation
   prefix (`k8s.io/ai-inference-tier`) that no admission webhook enforces.
   Caught by Checkov `CKV_K8S_11` / `CKV_K8S_12` and the Kyverno policy from K 8.D.7.

In addition, all `aws_security_group_rule` resources use the **deprecated form**
(AWS provider 5.31). K 8.D.6 migrates them to
`aws_vpc_security_group_ingress_rule` / `aws_vpc_security_group_egress_rule`
(5.35+). See `CHANGELOG-aws-provider.md` for the attribute mapping and `moved`
block guidance.

## Usage

### K 8.D.6 — patch-and-release agent

Feed the agent this directory plus `CHANGELOG-aws-provider.md`:

```
mrg-infra-seed/CHANGELOG-aws-provider.md
mrg-infra-seed/versions.tf
mrg-infra-seed/network.tf
mrg-infra-seed/eks-workers.tf
mrg-infra-seed/rds-access.tf
```

Ask it to bump `versions.tf` to `~> 5.40`, rewrite each
`aws_security_group_rule` to the correct type-specific resource (checking the
`type` attribute), and add a `moved` block per resource.

Validate with:

```sh
terraform init -upgrade
terraform validate
terraform plan -lock=false
```

The three plan-clean defects survive the migration — they are the input for K 8.D.7.

### K 8.D.7 — two-gate IaC-audit agent

Use the output of K 8.D.6 (or the fallback in
`artefacts/800-deep/_fallbacks/8.D.6.sample.md`).

Run the PR-time gate:

```sh
checkov -d . --framework terraform --output sarif
trivy config . --format sarif
```

All three defects should surface in the SARIF output. Feed it to the agent for
self-correction, then emit the Kyverno policy for apply-time enforcement.
