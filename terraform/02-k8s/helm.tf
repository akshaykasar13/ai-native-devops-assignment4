resource "helm_release" "crowdsec" {
  name       = "crowdsec"
  namespace  = kubernetes_namespace.platform.metadata[0].name
  repository = "https://crowdsecurity.github.io/helm-charts"
  chart      = "crowdsec"
  version    = "0.16.0"
  timeout    = 600

  values = [
    yamlencode({

      container_runtime = "containerd"

      agent = {
        enabled = true

        resources = {
          requests = {
            memory = "64Mi"
            cpu    = "50m"
          }
          limits = {
            memory = "128Mi"
            cpu    = "100m"
          }
        }

        acquisition = [
          {
            namespace = "api-platform"
            podName   = "*"
            program   = "nginx"
          }
        ]
      }

      lapi = {
        enabled = true

        resources = {
          requests = {
            memory = "64Mi"
            cpu    = "50m"
          }
          limits = {
            memory = "128Mi"
            cpu    = "100m"
          }
        }
      }

      service = {
        type = "ClusterIP"
      }

      collections = [
        "crowdsecurity/nginx",
        "crowdsecurity/kubernetes"
      ]
    })
  ]
}