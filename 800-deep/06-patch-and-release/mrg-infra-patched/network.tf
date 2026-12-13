resource "aws_security_group" "platform_ingress" {
  name        = "mrg-platform-ingress"
  description = "Inbound rules for the MRG platform services"
  vpc_id      = var.vpc_id

  tags = {
    Project     = "mrg"
    Environment = var.environment
  }
}

# DEFECT (kept on purpose, input for K 8.D.7): ingress rule open to 0.0.0.0/0 on port 22.
resource "aws_vpc_security_group_ingress_rule" "allow_ssh_admin" {
  security_group_id = aws_security_group.platform_ingress.id
  from_port         = 22
  to_port           = 22
  ip_protocol       = "tcp"
  cidr_ipv4         = "0.0.0.0/0"
  description       = "SSH admin access"
}

resource "aws_vpc_security_group_ingress_rule" "allow_https" {
  security_group_id = aws_security_group.platform_ingress.id
  from_port         = 443
  to_port           = 443
  ip_protocol       = "tcp"
  cidr_ipv4         = var.vpc_cidr
  description       = "HTTPS from VPC"
}

# protocol "-1": ports omitted (all ports); see migration notes.
resource "aws_vpc_security_group_egress_rule" "allow_all_egress" {
  security_group_id = aws_security_group.platform_ingress.id
  ip_protocol       = "-1"
  cidr_ipv4         = "0.0.0.0/0"
  description       = "All outbound traffic"
}

