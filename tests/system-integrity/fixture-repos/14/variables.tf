variable "log_level" {
  type        = string
  description = "Application log level."
  default     = "info"
}

variable "replicas" {
  type = number
}
