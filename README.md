# Azure Migrate & Enterprise Cloud Migration Factory

End-to-end datacenter-to-Azure migration factory covering **Azure Migrate discovery & dependency mapping**, a **Python right-sizing & wave-planning calculator**, **Post-Migration Validation PowerShell Suite** (AD join, DNS, AMA, Azure Backup, Tags, Disk SKU), and production **Wave Cutover Runbooks**.

## Architecture Overview

![Azure Migration Factory Architecture](docs/images/architecture.png)

## Deployment Workflow

![Azure Migration Factory Flow](docs/images/deployment-flow.png)

## Repository Contents

| Path | Description |
|---|---|
| `tools/azure_vm_rightsizing_planner.py` | Python CLI tool ingesting on-premises CPU/RAM/Disk utilization CSVs, calculating performance-based Azure VM SKU right-sizing, grouping migration waves, and outputting a Markdown + CSV plan. |
| `samples/onprem_inventory_sample.csv` | Realistic 8-server on-premises inventory CSV (AD, ERP, SQL, File, Web, Jump) for immediate testing. |
| `scripts/Invoke-PostMigrationValidation.ps1` | Automated Day-0 Azure VM validation checking VM Agent, AMA heartbeat, Hybrid Benefit, Backup protection, NSG attachment, and mandatory tags. |
| `scripts/Apply-MigrationWaveTagsAndLocks.ps1` | Applies standardized FinOps tags (`MigrationWave`, `CostCenter`, `Owner`) and `CanNotDelete` resource locks post-cutover. |
| `runbooks/migration-wave-cutover-sop.md` | Complete T-72h to T+24h cutover checklist, DNS TTL reduction, final delta sync, and rollback criteria. |

## Real-World Enterprise Context (Saudi Arabia & Egypt)

Structured multi-wave datacenter-to-Azure migration factory moving on-premises VMware/Hyper-V workloads from Riyadh/Cairo datacenters to Azure UAE North with Python right-sizing, dependency mapping, and zero-surprise wave cutovers.

## Prerequisites & Target Environment

| Requirement | Specification |
|---|---|
| **Azure Migrate** | Azure Migrate Project + Discovery/Replication Appliance on VMware/Hyper-V |
| **Connectivity** | Site-to-Site IPsec VPN or ExpressRoute to target Azure Hub-Spoke VNet |
| **Tooling** | Python 3.10+ (`csv`/`json`), Azure CLI, Az.Migrate PowerShell module |
| **Ports** | TCP 443 (Appliance replication), TCP 5985/5986 (WinRM Day-0 checks) |

## Quick-Start Implementation Steps

1. **Clone & Review Parameters:**
   ```bash
   git clone https://github.com/Eng-WaleedHassan/azure-migrate-enterprise-wave-factory.git
   cd azure-migrate-enterprise-wave-factory
   ```
2. **Run PowerShell Automation & Compliance Audits:**
   ```powershell
   .\scripts\Apply-MigrationWaveTagsAndLocks.ps1
   .\scripts\Invoke-PostMigrationValidation.ps1
   ```
3. **Execute Python Tooling / Audits:**
   ```bash
   python3 tools/azure_vm_rightsizing_planner.py
   ```

## Post-Deployment Verification Commands

```bash
Run Python right-sizing calculator on exported RVTools/Azure Migrate CSV
Execute Day-0 Post-Migration Validation PowerShell script on test-migrated VMs
Confirm AD domain join, DNS resolution, and application port reachability
```

## Deployment Gotchas & Lessons Learned

- Drop internal DNS TTL to 300 seconds 72 hours before each wave cutover and validate Hybrid Benefit licensing (`Windows_Server`) in the post-migration script to avoid 40% unnecessary compute spend.

## KSA & Egypt Multi-Site Topology & IP Plan

![azure-migrate-enterprise-wave-factory Topology](docs/images/topology-and-matrix.png)

## Enterprise IP Addressing & VLAN Allocation Plan (KSA & Egypt)

| Site / Segment | Subnet / CIDR | VLAN | Purpose & Security Zone |
|---|---|---|---|
| **Riyadh HQ — Core Servers & AD** | `10.10.10.0/24` | VLAN 10 | Domain Controllers, AD CS PKI, DNS/DHCP, Management |
| **Riyadh HQ — ERP & App Tier** | `10.10.20.0/24` | VLAN 20 | SQL Always On, VMware vCenter, ERP/SharePoint/RDS |
| **Riyadh HQ — Backup & Storage** | `10.10.30.0/24` | VLAN 30 | Veeam v12 Hardened Linux Immutable Repo, iSCSI/vSAN |
| **Cairo Operations / DR Site** | `10.20.10.0/24` | VLAN 10 | Cairo Local DC, Branch File Sync, Secondary Firewall |
| **Regional Branches (Jeddah/Dammam/Alex)** | `10.30.0.0/16` | VLAN 40 | Branch Users, POS/Kiosk, Branch Switching & Wi-Fi |
| **Azure UAE North Hub & Spokes** | `10.100.0.0/16` | Cloud VNet | GatewaySubnet, Azure Firewall, Private Endpoints, AVD |
| **Isolated OT / Medical IoT / Quarantine** | `10.90.0.0/24` | VLAN 90/999 | Zero-Trust Isolated Zone (No Direct Internet Egress) |


## Notion Workspace Integration

Import the bundled `notion/` folder (`notion/Notion-Project-Hub.md` + `notion/implementation-tasks.csv`) directly into **Notion** (*Settings → Import → Markdown & CSV*) for an interactive project hub and task board.

## Author, Services & Direct Contact

**Waleed Abdel Wanis Hassan Hassanin** — *Senior IT Infrastructure & Systems Engineer | Founder of ServaSpace*  
12+ years of hands-on enterprise experience across **Saudi Arabia (Riyadh — Council of Cooperative Societies, 2015–2024; Al Sabiqat Technical Consultant, 2024–Present)** and **Egypt (Cairo — Independent Senior Consultant & Founder of ServaSpace)**.

- **Personal CV & Portfolio Website:** [https://waleedhassan.servaspace.com](https://waleedhassan.servaspace.com) *(Official ATS Executive CV & PDF)*
- **Enterprise IT & Cloud Services:** [https://servaspace.com](https://servaspace.com)
- **WhatsApp (Primary):** [+20 103 7777 823](https://wa.me/201037777823)
- **WhatsApp (Secondary):** [+20 155 44 82 882](https://wa.me/201554482882)
- **LinkedIn:** [https://www.linkedin.com/in/Eng-WaleedHassan](https://www.linkedin.com/in/Eng-WaleedHassan)
- **GitHub:** [https://github.com/Eng-WaleedHassan](https://github.com/Eng-WaleedHassan)
- **Email:** [eng.waleedhassan12@gmail.com](mailto:eng.waleedhassan12@gmail.com)
- **Certifications:** Fortinet NSE 4 FortiOS (2026) | Microsoft SC-300, AZ-104, MD-102 (2026) | Cisco CCNP Enterprise | MCSE (Cloud, Productivity, SharePoint, Server) | MCSA | Veeam & VMware Enterprise Specialist
