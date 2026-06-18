variable "databricks_host" {
  description = "Databricks workspace host. Use a learning or demo workspace only."
  type        = string
  default     = "https://example.cloud.databricks.com"
}

variable "workspace_project_path" {
  description = "Workspace folder path for the project."
  type        = string
  default     = "/Users/your.email@example.com/credit-risk-lakehouse"
}
