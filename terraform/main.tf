terraform {
  required_version = ">= 1.5.0"

  required_providers {
    databricks = {
      source  = "databricks/databricks"
      version = "~> 1.50"
    }
  }
}

# Concept only:
# In a real workspace, authentication should come from secure environment
# variables or a secret manager. Do not hard-code tokens in this file.
provider "databricks" {
  host = var.databricks_host
}

resource "databricks_directory" "project" {
  path = var.workspace_project_path
}

# Placeholder notebook resource. Replace source paths after Databricks export.
resource "databricks_notebook" "bronze_ingestion" {
  path     = "${databricks_directory.project.path}/01_bronze_ingestion"
  language = "PYTHON"
  content_base64 = base64encode(
    "# Placeholder notebook. Import the real Databricks notebook later."
  )
}
