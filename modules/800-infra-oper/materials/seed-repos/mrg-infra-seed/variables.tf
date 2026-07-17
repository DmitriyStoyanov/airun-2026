variable "aws_region" {
  description = "AWS region for all resources"
  type        = string
  default     = "eu-west-1"
}

variable "environment" {
  description = "Deployment environment (staging | production)"
  type        = string
  default     = "staging"
}

variable "vpc_id" {
  description = "ID of the VPC where all security groups are created"
  type        = string
}

variable "vpc_cidr" {
  description = "CIDR block of the VPC, used for intra-VPC ingress rules"
  type        = string
  default     = "10.0.0.0/16"
}

variable "eks_cluster_endpoint" {
  description = "EKS cluster API server endpoint"
  type        = string
}

variable "eks_cluster_ca" {
  description = "Base64-encoded EKS cluster CA certificate"
  type        = string
  sensitive   = true
}

variable "eks_cluster_token" {
  description = "Bearer token for EKS cluster authentication"
  type        = string
  sensitive   = true
}

variable "eks_control_plane_sg_id" {
  description = "Security group ID of the EKS control plane (used for worker ingress rules)"
  type        = string
}
