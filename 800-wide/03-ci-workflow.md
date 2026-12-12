# 03 — CI/CD workflow for `cart-api` + fresh-session supply-chain audit

**Kata:** K 8.W.3 — Generate a CI/CD workflow, then audit its supply chain in a fresh session (`modules/800-infra-oper/800-wide-katas.md`)
**Running case:** Case A — Meridian Retail Group (MRG), service `cart-api` (`modules/001-reference-cases.md`)
**Status:** DRAFT (write mode). Both sessions were run by the tutor (fresh Haiku subagents), not by you.

## 1. Input

Ask (kata): *"Build, test, security-scan, and deploy `cart-api` as a container image on every push to `main`."*
Deploy target: the K 8.W.2 manifest (`800-wide/02-deploy-manifest.md`). Case A runs on AWS EKS (`001-reference-cases.md`), so the prompt added: GitHub Actions, registry AWS ECR (both are my assumptions, see §5).

## 2. Generated workflow (first draft, unedited)

```yaml
name: cart-api-build-deploy

on:
  push:
    branches: [main]

permissions:
  contents: read

concurrency:
  group: cart-api-main
  cancel-in-progress: false

env:
  AWS_REGION: ${{ vars.AWS_REGION || 'us-east-1' }}
  ECR_REPOSITORY: cart-api
  EKS_CLUSTER_NAME: ${{ vars.EKS_CLUSTER_NAME }}
  K8S_NAMESPACE: ${{ vars.K8S_NAMESPACE || 'default' }}
  K8S_MANIFEST: k8s/cart-api-deployment.yaml

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      # Assumes the Dockerfile has a "test" stage that runs the unit tests.
      - name: Run tests
        run: docker build --target test -t cart-api:test .

  build-scan-push:
    needs: test
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    outputs:
      image: ${{ steps.meta.outputs.image }}
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Configure AWS credentials (OIDC)
        uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: ${{ secrets.AWS_ROLE_TO_ASSUME }}
          aws-region: ${{ env.AWS_REGION }}

      - name: Log in to Amazon ECR
        id: ecr
        uses: aws-actions/amazon-ecr-login@v2

      - name: Compute image reference
        id: meta
        env:
          REGISTRY: ${{ steps.ecr.outputs.registry }}
        run: |
          echo "image=${REGISTRY}/${ECR_REPOSITORY}:${GITHUB_SHA}" >> "$GITHUB_OUTPUT"

      - name: Build image
        env:
          IMAGE: ${{ steps.meta.outputs.image }}
        run: docker build -t "$IMAGE" .

      # Scan before pushing so a vulnerable image never reaches the registry.
      - name: Scan image with Trivy
        uses: aquasecurity/trivy-action@0.28.0
        with:
          image-ref: ${{ steps.meta.outputs.image }}
          severity: CRITICAL,HIGH
          ignore-unfixed: true
          exit-code: '1'

      - name: Push image to ECR
        env:
          IMAGE: ${{ steps.meta.outputs.image }}
        run: docker push "$IMAGE"

  deploy:
    needs: build-scan-push
    runs-on: ubuntu-latest
    environment: production
    permissions:
      contents: read
      id-token: write
    env:
      IMAGE: ${{ needs.build-scan-push.outputs.image }}
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Configure AWS credentials (OIDC)
        uses: aws-actions/configure-aws-credentials@v4
        with:
          role-to-assume: ${{ secrets.AWS_ROLE_TO_ASSUME }}
          aws-region: ${{ env.AWS_REGION }}

      - name: Configure kubectl for EKS
        run: aws eks update-kubeconfig --name "$EKS_CLUSTER_NAME" --region "$AWS_REGION"

      # Replace the cart-api:latest placeholder in the manifest with the immutable SHA-tagged ECR image.
      - name: Render manifest
        run: |
          sed "s|cart-api:latest|${IMAGE}|g" "$K8S_MANIFEST" > "$RUNNER_TEMP/cart-api-deployment.yaml"

      - name: Apply manifest
        run: kubectl apply -n "$K8S_NAMESPACE" -f "$RUNNER_TEMP/cart-api-deployment.yaml"

      - name: Wait for rollout
        run: kubectl -n "$K8S_NAMESPACE" rollout status deployment/cart-api --timeout=300s
```

## 3. Fresh-session audit (step 2)

New subagent, only the workflow pasted. Prompt: *"Audit this CI/CD workflow against six supply-chain controls: pinned action versions, OIDC short-lived credentials vs long-lived secrets, image signing/provenance, dependency and image scanning, least-privilege token permissions, a rollback gate. For each: present / missing / partial, and the one-line fix."*

| # | Control | Verdict | Evidence | One-line fix |
|---|---|---|---|---|
| 1 | Pinned action versions | **Partial** | All `uses:` are mutable tags: `checkout@v4` (x3), `configure-aws-credentials@v4` (x2), `amazon-ecr-login@v2`, `trivy-action@0.28.0`. No SHAs. | Pin every `uses:` to a full commit SHA with a `# vX.Y.Z` comment; let Dependabot/Renovate bump. |
| 2 | OIDC vs long-lived secrets | Present | `id-token: write` on two jobs, `role-to-assume`, no `AWS_ACCESS_KEY_ID`. | Keep; check the IAM trust policy restricts `sub` to this repo, `main` and `environment:production` (not visible in the file). |
| 3 | Image signing / provenance | **Missing** | Plain `docker push` of a SHA tag; digest never captured; deploy uses a tag, not a digest. | Sign the pushed digest with keyless `cosign`, build with provenance/SBOM, verify before `kubectl apply`, deploy by `@sha256:` digest. |
| 4 | Dependency + image scanning | **Partial** | Trivy image scan before push is good. No source/dependency/secret scan; `ignore-unfixed: true` hides unpatched findings. | Add `trivy fs --scanners vuln,secret` to `test`; enable ECR scan-on-push and immutable tags. |
| 5 | Least-privilege token scope | Present | Top-level `contents: read`; `id-token: write` only on the two jobs that need it; no `pull_request` trigger. | None required; optionally make `test` permissions explicit. |
| 6 | Rollback gate | **Partial** | `rollout status --timeout=300s` fails the job, but nothing reverts: no `rollout undo`, no `if: failure()`, no smoke test. | Record the current revision before apply; `if: failure()` step with `kubectl rollout undo` plus a smoke test. |

Extra findings from the auditor (outside the six): the `sed` render step succeeds silently if `cart-api:latest` is missing (then the old image is applied); `environment: production` protects only if required reviewers are set in GitHub; the Dockerfile (base image, `test` stage) was not audited.

## 4. Check against the kata (step 3)

The kata expects the usual misses: unpinned `@v4` tags, a long-lived registry password, no image signing.

- **Matched:** unpinned tags (#1), no image signing (#3), rollback only forward (#6, the tip in the kata).
- **Did NOT happen:** the draft already used OIDC (no stored AWS keys) and a scoped `permissions` block, so the "long-lived secret" miss did not appear. One surviving long-lived item: none seen in the file, but `AWS_ROLE_TO_ASSUME` is a secret holding a role ARN only.
- **Not in the kata's list but real:** the silent `sed` render failure, and the manifest from K 8.W.2 still has `:latest`, which this workflow relies on as a placeholder. Both fixes belong together.
- The audit is **not independent proof**: generator and auditor are the same model family (Haiku), and nothing was executed.

## 5. Assumptions and open items

1. **GitHub Actions + AWS ECR + EKS** are my choices. Case A names AWS EKS only; the CI system and registry are not in the case. Tell me if MRG (or your team) uses GitLab CI or another registry.
2. Not run: no `actionlint`/`yamllint` installed, workflow not executed or pushed. Syntax is unchecked.
3. The workflow expects `k8s/cart-api-deployment.yaml` and a Dockerfile `test` stage. Neither exists in this repo; names are the model's.
4. `AWS_REGION` default `us-east-1`, namespace `default`, role/cluster names are placeholders, not MRG facts.
5. Auditor claims (e.g. mutable tag behaviour, `ignore-unfixed` effect) are standard, not tested here.
6. I did not pin SHAs in this file: some tag lookups I tried returned annotated-tag objects or 404 (trivy-action `0.28.0`), so real pinning must be done and verified by you or Renovate.
7. Feeds K 8.W.4 (rollback gate is the link to the incident) and the security handoff.

## Sources

- `modules/800-infra-oper/800-wide-katas.md`, Kata K 8.W.3
- `modules/800-infra-oper/800-wide-theory.md`, Block 2 (CI/CD and supply-chain controls)
- `modules/001-reference-cases.md`, Case A
- `800-wide/02-deploy-manifest.md` (K 8.W.2 manifest)
