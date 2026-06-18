-- Bronze table for the first synthetic credit risk dataset.
-- This reads the CSV uploaded to a Unity Catalog volume in Databricks.

DROP TABLE IF EXISTS workspace.default.bronze_credit_card_default;

CREATE TABLE workspace.default.bronze_credit_card_default AS
SELECT *
FROM read_files(
    '/Volumes/workspace/default/credit_risk_raw/credit_card_default_1y_3650.csv',
    format => 'csv',
    header => true,
    inferSchema => true
);
