output "project_workspace_path" {
  description = "Databricks workspace path created for the project."
  value       = databricks_directory.project.path
}
