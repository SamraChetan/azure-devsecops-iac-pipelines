# Azure DevSecOps IaC Pipelines

[![Azure DevOps](https://img.shields.io/badge/Azure_DevOps-Pipelines-0078D7?style=for-the-badge&logo=azuredevops&logoColor=white)](https://azure.microsoft.com/en-us/services/devops/)
[![Security](https://img.shields.io/badge/DevSecOps-Checkov_%2B_tfsec-blueviolet?style=for-the-badge)](https://www.checkov.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

Enterprise-grade, reusable **Azure DevOps YAML pipeline templates** for multi-region Azure Terraform delivery: **Validate**, **Security Scan**, **Cost Estimation**, **Approval-Gated Apply**, and **Scheduled Drift Detection**.

## Pipeline Flow

```mermaid
flowchart LR
    V["Validate (fmt + validate)"] --> S["Security Scan (Checkov + tfsec)"]
    S --> C["Cost Estimation (Infracost)"]
    C --> A["Approval-Gated Apply (India + USA)"]
    A --> D["Scheduled Drift Detection"]
```

## Repository Structure

```text
azure-devsecops-iac-pipelines/
├── templates/
│   ├── validate.yml
│   ├── security-scan.yml
│   ├── cost-estimation.yml
│   ├── apply.yml
│   └── drift-detection.yml
├── scripts/
│   └── drift-summary.py
├── .gitignore
├── LICENSE
└── README.md
```

## Quick Start

Reference any template from your Azure DevOps `azure-pipelines.yml`:

```yaml
stages:
  - template: templates/validate.yml
  - template: templates/security-scan.yml
  - template: templates/cost-estimation.yml
  - template: templates/apply.yml
    parameters:
      environment: prod
```
