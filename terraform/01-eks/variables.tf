variable "region" {
  default = "ap-south-1"
}

variable "cluster_name" {
  default = "ai-native-eks"
}

variable "node_instance_type" {
  default = "t3.small"
}

variable "desired_nodes" {
  default = 2
}