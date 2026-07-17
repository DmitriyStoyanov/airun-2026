resource "aws_security_group" "platform_ingress" {
  name        = "mrg-platform-ingress"
  description = "Inbound rules for the MRG platform services"
  vpc_id      = var.vpc_id

  tags = {
    Project     = "mrg"
    Environment = var.environment
  }
}

# DEFECT: ingress rule open to 0.0.0.0/0 on port 22.
# aws_security_group_rule is deprecated as of AWS provider 5.35 — see CHANGELOG-aws-provider.md.
resource "aws_security_group_rule" "allow_ssh_admin" {
  type              = "ingress"
  security_group_id = aws_security_group.platform_ingress.id
  from_port         = 22
  to_port           = 22
  protocol          = "tcp"
  cidr_blocks       = ["0.0.0.0/0"]
  description       = "SSH admin access"
}

# aws_security_group_rule is deprecated as of AWS provider 5.35 — see CHANGELOG-aws-provider.md.
resource "aws_security_group_rule" "allow_https" {
  type              = "ingress"
  security_group_id = aws_security_group.platform_ingress.id
  from_port         = 443
  to_port           = 443
  protocol          = "tcp"
  cidr_blocks       = [var.vpc_cidr]
  description       = "HTTPS from VPC"
}

# aws_security_group_rule is deprecated as of AWS provider 5.35 — see CHANGELOG-aws-provider.md.
resource "aws_security_group_rule" "allow_all_egress" {
  type              = "egress"
  security_group_id = aws_security_group.platform_ingress.id
  from_port         = 0
  to_port           = 0
  protocol          = "-1"
  cidr_blocks       = ["0.0.0.0/0"]
  description       = "All outbound traffic"
}
