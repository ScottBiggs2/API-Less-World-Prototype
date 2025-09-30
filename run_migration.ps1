# ============================
# Migration Wrapper Script
# ============================

# Variables
$BoxSource   = "C:\Users\sbiggs_theConcordant\Box"
$StagingPath = "F:\Box_Staging"
$OneDriveDst = "C:\Users\sbiggs_theConcordant\OneDrive - Northeastern University\concordantTest"
$LogPath     = $OneDriveDst   # <--- Reports now land in OneDrive folder
$ReportScript = "F:\migration_report.py"

# Ensure staging exists
New-Item -ItemType Directory -Force -Path $StagingPath | Out-Null

Write-Host "=== Step 1: Copy from Box to Staging ==="
robocopy $BoxSource $StagingPath /E /COPY:DAT /DCOPY:T /R:5 /W:10 /LOG:"$LogPath\box_to_staging.log"

Write-Host "=== Step 2: Copy from Staging to OneDrive ==="
robocopy $StagingPath $OneDriveDst /E /COPY:DAT /DCOPY:T /R:5 /W:10 /LOG:"$LogPath\staging_to_onedrive.log"

Write-Host "=== Step 3: Generate migration report with Python ==="
& "C:\Users\sbiggs_theConcordant\AppData\Local\Programs\Python\Python313\python.exe" $ReportScript $OneDriveDst

Write-Host "=== Step 4: Cleanup staging folder ==="
Remove-Item -Path "$StagingPath\*" -Recurse -Force

Write-Host "=== Migration Complete ==="
