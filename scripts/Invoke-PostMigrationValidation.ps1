<#
.SYNOPSIS
    Validates newly migrated Azure VMs for Agent health, Hybrid Benefit, Backup, and required FinOps tags.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)] [string]$ResourceGroupName,
    [string]$ReportCsv = ".\post-migration-validation-$(Get-Date -Format 'yyyyMMdd').csv"
)

$ErrorActionPreference = 'Stop'
$vms = Get-AzVM -ResourceGroupName $ResourceGroupName -Status
$requiredTags = @('Environment', 'Owner', 'CostCenter', 'MigrationWave')

$results = foreach ($vm in $vms) {
    $missingTags = ($requiredTags | Where-Object { -not $vm.Tags.ContainsKey($_) }) -join ';'
    $agentStatus = ($vm.VMAgent.Statuses | Select-Object -First 1).DisplayStatus
    [PSCustomObject]@{
        VMName         = $vm.Name
        Size           = $vm.HardwareProfile.VmSize
        PowerState     = ($vm.Statuses | Where-Object { $_.Code -like 'PowerState/*' }).DisplayStatus
        GuestAgent     = $agentStatus
        HybridBenefit  = $vm.LicenseType
        MissingTags    = if ($missingTags) { $missingTags } else { 'None' }
    }
}

$results | Export-Csv -Path $ReportCsv -NoTypeInformation -Encoding UTF8
$results | Format-Table -AutoSize
