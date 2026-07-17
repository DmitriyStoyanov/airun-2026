# AWS Provider CHANGELOG (selected excerpts for MRG migration)

Excerpted from the HashiCorp AWS provider release notes. Full history:
https://github.com/hashicorp/terraform-provider-aws/blob/main/CHANGELOG.md

---

## 5.40.0 (2024-10-15)

### Bug Fixes
- `aws_vpc_security_group_ingress_rule` / `aws_vpc_security_group_egress_rule`:
  fixed edge case where `referenced_security_group_id` and `cidr_ipv4` were both
  accepted in the same rule block (now correctly rejected at plan time).

---

## 5.35.0 (2024-08-20)

### BREAKING CHANGES

**`aws_security_group_rule` is deprecated** and will be removed in a future major
version. All existing configurations using this resource must migrate to the
type-specific replacements below.

#### Migration table

| Old resource             | `type` attribute | New resource                                    |
|--------------------------|------------------|-------------------------------------------------|
| `aws_security_group_rule` | `"ingress"`     | `aws_vpc_security_group_ingress_rule`           |
| `aws_security_group_rule` | `"egress"`      | `aws_vpc_security_group_egress_rule`            |

#### Attribute mapping

| Old attribute             | New attribute             | Notes                                      |
|---------------------------|---------------------------|--------------------------------------------|
| `security_group_id`       | `security_group_id`       | Unchanged                                  |
| `type`                    | _(removed)_               | Encoded in the resource type               |
| `from_port`               | `from_port`               | Unchanged                                  |
| `to_port`                 | `to_port`                 | Unchanged                                  |
| `protocol`                | `ip_protocol`             | Renamed; `-1` → `"-1"` stays valid         |
| `cidr_blocks`             | `cidr_ipv4`               | List → single string; split into multiple rules if you need multiple CIDRs |
| `ipv6_cidr_blocks`        | `cidr_ipv6`               | Same as above                              |
| `source_security_group_id`| `referenced_security_group_id` | Renamed                               |
| `description`             | `description`             | Unchanged                                  |
| `self`                    | `referenced_security_group_id = security_group_id` | Use self-reference instead |

#### State migration

Add a `moved` block for each renamed resource to preserve local tfstate and avoid
destroy-and-recreate:

```hcl
moved {
  from = aws_security_group_rule.allow_https
  to   = aws_vpc_security_group_ingress_rule.allow_https
}
```

#### Example: before and after

Before (deprecated):

```hcl
resource "aws_security_group_rule" "allow_https" {
  type              = "ingress"
  security_group_id = aws_security_group.platform_ingress.id
  from_port         = 443
  to_port           = 443
  protocol          = "tcp"
  cidr_blocks       = [var.vpc_cidr]
  description       = "HTTPS from VPC"
}
```

After (5.35+):

```hcl
resource "aws_vpc_security_group_ingress_rule" "allow_https" {
  security_group_id = aws_security_group.platform_ingress.id
  from_port         = 443
  to_port           = 443
  ip_protocol       = "tcp"
  cidr_ipv4         = var.vpc_cidr
  description       = "HTTPS from VPC"
}

moved {
  from = aws_security_group_rule.allow_https
  to   = aws_vpc_security_group_ingress_rule.allow_https
}
```

---

## 5.31.0 (2024-06-04)

### Enhancements
- `aws_eks_node_group`: added `node_repair_config` block to support automatic
  node repair (GA in EKS 1.31+).
- `aws_s3_bucket`: added `object_lock_configuration` inline block support for
  default retention.
