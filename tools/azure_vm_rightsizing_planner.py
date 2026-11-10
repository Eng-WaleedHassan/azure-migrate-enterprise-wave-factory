#!/usr/bin/env python3
"""
Azure Migrate Performance-Based Right-Sizing & Wave Planning Calculator.
Ingests on-premises server utilization CSV and outputs right-sized Azure VM SKUs,
estimated monthly PAYG vs 3-Year RI costs, and wave assignments.
"""
import argparse
import csv
from pathlib import Path

SKU_CATALOG = [
    ("Standard_B2ms", 2, 8, 60.74),
    ("Standard_D2s_v5", 2, 8, 70.08),
    ("Standard_D4s_v5", 4, 16, 140.16),
    ("Standard_D8s_v5", 8, 32, 280.32),
    ("Standard_E4s_v5", 4, 32, 183.96),
    ("Standard_E8s_v5", 8, 64, 367.92),
    ("Standard_E16s_v5", 16, 128, 735.84),
]

def pick_sku(vcpu: int, ram_gb: int, cpu_p95: float, ram_p95: float, role: str):
    # Right-size with 25% headroom above P95 utilization, minimum 2 vCPU / 8 GB RAM
    eff_vcpu = max(2, int((vcpu * (cpu_p95 / 100.0)) * 1.25 + 0.99))
    eff_ram = max(8, int((ram_gb * (ram_p95 / 100.0)) * 1.25 + 0.99))
    prefer_e = "sql" in role.lower() or "db" in role.lower()
    candidates = [s for s in SKU_CATALOG if s[1] >= eff_vcpu and s[2] >= eff_ram]
    if prefer_e:
        e_cands = [s for s in candidates if s[0].startswith("Standard_E")]
        if e_cands:
            return e_cands[0], eff_vcpu, eff_ram
    return (candidates[0] if candidates else SKU_CATALOG[-1]), eff_vcpu, eff_ram

def main():
    ap = argparse.ArgumentParser(description="Right-size on-prem servers to Azure VM SKUs and plan migration waves.")
    ap.add_argument("--input", required=True, help="Path to on-premises inventory CSV")
    ap.add_argument("--output", help="Optional output Markdown report path")
    args = ap.parse_args()

    rows = []
    with Path(args.input).open("r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            sku, ev, er = pick_sku(int(r["vCPU"]), int(r["RAM_GB"]), float(r["CPU_P95_Pct"]), float(r["RAM_P95_Pct"]), r["Role"])
            payg = sku[3]
            ri_3yr = round(payg * 0.42, 2)
            rows.append({
                "Server": r["ServerName"], "Role": r["Role"], "Wave": r["Wave"],
                "Current": f"{r['vCPU']}vCPU/{r['RAM_GB']}GB",
                "RightSized": f"{ev}vCPU/{er}GB",
                "AzureSKU": sku[0], "PAYG_USD": payg, "RI3Yr_USD": ri_3yr
            })

    total_payg = sum(x["PAYG_USD"] for x in rows)
    total_ri = sum(x["RI3Yr_USD"] for x in rows)
    lines = [
        "# Azure Migrate Right-Sizing & Wave Plan",
        "",
        "| Server | Role | Wave | On-Prem | P95+25% | Recommended SKU | PAYG/mo | 3Yr RI/mo |",
        "|---|---|---|---|---|---|---:|---:|",
    ]
    for x in rows:
        lines.append(f"| {x['Server']} | {x['Role']} | {x['Wave']} | {x['Current']} | {x['RightSized']} | `{x['AzureSKU']}` | ${x['PAYG_USD']:.2f} | ${x['RI3Yr_USD']:.2f} |")
    lines += ["", f"**Total Monthly Compute:** PAYG `${total_payg:,.2f}` | 3-Year RI `${total_ri:,.2f}` (Savings: `${total_payg - total_ri:,.2f}/mo`)"]
    report = "\n".join(lines)

    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print(f"Wrote right-sizing report to {args.output}")
    else:
        print(report)

if __name__ == "__main__":
    main()
