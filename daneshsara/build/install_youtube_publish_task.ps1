# Registers (or removes) the daily Windows task for run_youtube_publish.ps1. Run it only after Maryam said yes to daily publishing.
#   powershell -ExecutionPolicy Bypass -File daneshsara\build\install_youtube_publish_task.ps1
#   powershell -ExecutionPolicy Bypass -File daneshsara\build\install_youtube_publish_task.ps1 -Uninstall
# If the computer is off at that time, Windows runs the task as soon as it is on again.
param([string]$Time = "09:20", [switch]$Uninstall)

$TaskName = "DaneshsaraYouTubePublish"
if ($Uninstall) { Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false; Write-Host "Removed: $TaskName"; exit 0 }

$Runner = Join-Path $PSScriptRoot "run_youtube_publish.ps1"
$Action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`""
$Trigger = New-ScheduledTaskTrigger -Daily -At $Time
$Settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Minutes 45)
Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -Force -ErrorAction Stop | Out-Null
Get-ScheduledTaskInfo -TaskName $TaskName | Select-Object TaskName, NextRunTime | Format-List
