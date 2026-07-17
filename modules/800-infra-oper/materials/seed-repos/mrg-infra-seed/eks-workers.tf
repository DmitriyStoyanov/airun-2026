resource "aws_security_group" "eks_workers" {
  name        = "mrg-eks-workers"
  description = "Security group for EKS worker nodes"
  vpc_id      = var.vpc_id

  tags = {
    Project     = "mrg"
    Environment = var.environment
  }
}

# aws_security_group_rule is deprecated as of AWS provider 5.35 — see CHANGELOG-aws-provider.md.
resource "aws_security_group_rule" "eks_node_ingress_self" {
  type                     = "ingress"
  security_group_id        = aws_security_group.eks_workers.id
  source_security_group_id = aws_security_group.eks_workers.id
  from_port                = 0
  to_port                  = 65535
  protocol                 = "tcp"
  description              = "Allow inter-node communication"
}

# aws_security_group_rule is deprecated as of AWS provider 5.35 — see CHANGELOG-aws-provider.md.
resource "aws_security_group_rule" "eks_node_ingress_cluster" {
  type                     = "ingress"
  security_group_id        = aws_security_group.eks_workers.id
  source_security_group_id = var.eks_control_plane_sg_id
  from_port                = 1025
  to_port                  = 65535
  protocol                 = "tcp"
  description              = "Allow control plane to workers (ephemeral ports)"
}

# aws_security_group_rule is deprecated as of AWS provider 5.35 — see CHANGELOG-aws-provider.md.
resource "aws_security_group_rule" "eks_node_egress_all" {
  type              = "egress"
  security_group_id = aws_security_group.eks_workers.id
  from_port         = 0
  to_port           = 0
  protocol          = "-1"
  cidr_blocks       = ["0.0.0.0/0"]
  description       = "Allow all outbound from workers"
}

# DEFECT: no resources.limits on the container (CPU and memory unbounded).
# DEFECT: fabricated annotation prefix "k8s.io/ai-inference-tier" — not a registered Kubernetes prefix;
#         admission webhooks that inspect this key enforce nothing.
resource "kubernetes_deployment" "recommendation_api" {
  metadata {
    name      = "recommendation-api"
    namespace = "mrg-platform"
    labels = {
      app     = "recommendation-api"
      version = "v2.14.1"
    }
    annotations = {
      "mrg.internal/owner"        = "platform-team"
      "ai.mrg.epam/model-version" = "gpt-4o-mini-2024-07-18"
      "k8s.io/ai-inference-tier"  = "standard"
    }
  }

  spec {
    replicas = 2

    selector {
      match_labels = {
        app = "recommendation-api"
      }
    }

    template {
      metadata {
        labels = {
          app     = "recommendation-api"
          version = "v2.14.1"
        }
      }

      spec {
        container {
          name  = "recommendation-api"
          image = "mrg-registry.ecr.eu-west-1.amazonaws.com/recommendation-api:v2.14.1"

          port {
            name           = "http"
            container_port = 8080
            protocol       = "TCP"
          }

          env {
            name  = "MODEL_ENDPOINT"
            value = "http://litellm-proxy.mrg-platform.svc.cluster.local:4000"
          }

          env {
            name  = "LOG_LEVEL"
            value = "info"
          }

          liveness_probe {
            http_get {
              path = "/healthz"
              port = 8080
            }
            initial_delay_seconds = 15
            period_seconds        = 10
          }

          readiness_probe {
            http_get {
              path = "/readyz"
              port = 8080
            }
            initial_delay_seconds = 5
            period_seconds        = 5
          }

          # no resources block — CPU and memory limits absent
        }
      }
    }
  }
}
