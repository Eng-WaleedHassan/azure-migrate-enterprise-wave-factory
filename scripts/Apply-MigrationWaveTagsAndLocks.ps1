<#
.SYNOPSIS
    Applies FinOps governance tags and CanNotDelete locks to cutover VMs in a migration wave.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)] [string]$ResourceGroupName,
    [Parameter(Mandatory)] [string]$WaveName,
    [Parameter(Mandatory)] [string]$CostCenter
)

$ErrorActionPreference = 'Stop'
$vms = Get-AzVM -ResourceGroupName $ResourceGroupName
foreach ($vm in $vms) {
    Update-AzTag -ResourceId $vm.Id -Tag @{ MigrationWave = $WaveName; CostCenter = $CostCenter; ManagedBy = 'CloudOps' } -Operation Merge | Out-Null
    if (-not (Get-AzResourceLock -ResourceGroupName $ResourceGroupName -ResourceName $vm.Name -ResourceType 'Microsoft.Compute/virtualMachines' -ErrorAction SilentlyContinue)) {
        New-AzResourceLock -LockName "lock-prod-$($vm.Name)" -LockLevel CanNotDelete -ResourceGroupName $ResourceGroupName `
            -ResourceName $vm.Name -ResourceType 'Microsoft.Compute/virtualMachines' -Force | Out-Null
    }
}
Write-Host "Applied wave tags and CanNotDelete locks across $($vms.Count) VMs." -ForegroundColor Green
