resource "aws_security_group" "rds_access" {
  name        = "mrg-rds-access"
  description = "Ingress rules for RDS instances accessed by EKS workers"
  vpc_id      = var.vpc_id

  tags = {
    Project     = "mrg"
    Environment = var.environment
  }
}

# aws_security_group_rule is deprecated as of AWS provider 5.35 — see CHANGELOG-aws-provider.md.
resource "aws_security_group_rule" "rds_ingress_eks" {
  type                     = "ingress"
  security_group_id        = aws_security_group.rds_access.id
  source_security_group_id = aws_security_group.eks_workers.id
  from_port                = 5432
  to_port                  = 5432
  protocol                 = "tcp"
  description              = "PostgreSQL from EKS workers"
}

resource "aws_s3_bucket" "rds_backups" {
  bucket = "mrg-platform-rds-backups-${var.environment}"

  tags = {
    Project     = "mrg"
    Environment = var.environment
    DataClass   = "confidential"
  }
}

resource "aws_s3_bucket_versioning" "rds_backups" {
  bucket = aws_s3_bucket.rds_backups.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "rds_backups" {
  bucket = aws_s3_bucket.rds_backups.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# DEFECT: aws_s3_bucket_public_access_block is missing for mrg-platform-rds-backups-<env>.
# terraform plan accepts this configuration without error; Checkov CKV_AWS_53 / CKV2_AWS_6 catches it.
