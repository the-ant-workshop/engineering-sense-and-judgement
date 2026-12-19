variable "instance_count" {
  type = number
}

resource "platform_web_app" "app" {
  name           = "app"
  instance_count = var.instance_count
  start_command  = "python -m app.serve"
}
