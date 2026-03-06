resource "helm_release" "kong" {
  name       = "kong"
  namespace  = kubernetes_namespace.platform.metadata[0].name
  repository = "https://charts.konghq.com"
  chart      = "kong"
  version    = "2.34.0"

  values = [
    yamlencode({
      ingressController = {
        enabled = true
      }

      env = {
        database = "off"
      }

      proxy = {
        type = "LoadBalancer"
      }

      admin = {
        enabled = true
        type    = "ClusterIP"
      }
    })
  ]
}