# 📦 Box → OneDrive Migration Service

This repo contains a **lightweight migration pipeline** for moving organizational files from **Box** into **Microsoft OneDrive/SharePoint**, using a Windows VM as an intermediary.  
It combines **PowerShell**, **Robocopy**, and a thin **Python reporting service**.

---

## 🚀 How It Works

### Workflow
1. **Box Drive** hydrates local files onto the VM.  
2. Files are copied into a **staging folder** on the data disk (`F:\Box_Staging`).  
3. Files are then mirrored into the **OneDrive-synced folder**.  
4. **Python script** generates a migration report (TXT/MD/PDF).  
5. Reports are written into the OneDrive target folder.  
6. Staging folder is securely wiped after migration.  

---

## 📂 Folder Structure

```
F:\
  Box_Staging\        # temporary working copy of Box files
  run_migration.ps1    # PowerShell wrapper (main entry point)
  migration_report.py  # Python reporting script
```

OneDrive sync client handles uploading the final files + reports to the cloud.

---

## 🛠 Requirements

- **Windows Server 2022** VM (Azure recommended)
- **Box Drive** client installed & signed in
- **OneDrive Sync** client installed & signed in
- **Python 3.13+** (with pip packages):
  ```powershell
  pip install pandas reportlab
  ```

---

## ▶️ Usage

### 1. Run Migration
From PowerShell:

```powershell
powershell.exe -ExecutionPolicy Bypass -File F:\run_migration.ps1
```

This will:
- Copy Box → Staging
- Copy Staging → OneDrive
- Generate a report
- Clean staging

### 2. Outputs
- Migrated files land in your OneDrive folder:  
  ```
  C:\Users\sbiggs_theConcordant\OneDrive - Northeastern University\concordantTest\
  ```
- Reports (`.txt`, `.md`, `.pdf`) appear alongside migrated files.
- Robocopy logs can be directed into OneDrive as well (optional).

---

## 📊 Reports

Each migration produces:
- **migration_report.txt** (plain text)
- **migration_report.md** (markdown for GitHub / wikis)
- **migration_report.pdf** (printable)

These include:
- File count
- Total size
- Largest file
- Timestamp
- Success message

---

## 🔒 Security & Cleanup

- Staging folder is **wiped** automatically at the end of each run:  
  ```powershell
  Remove-Item -Path "F:\Box_Staging\*" -Recurse -Force
  ```
- Only reports and migrated files remain in OneDrive.

---

## 📌 Notes on File Paths

- **Box Sync Folder**:  
  `C:\Users\sbiggs_theConcordant\Box`

- **OneDrive Target Folder** (example for Northeastern University account):  
  `C:\Users\sbiggs_theConcordant\OneDrive - Northeastern University\concordantTest`

- **Staging Folder (data disk)**:  
  `F:\Box_Staging`

- **Wrapper Script**:  
  `F:\run_migration.ps1`

- **Report Script**:  
  `F:\migration_report.py`

> Adjust these if your username, organization, or OneDrive path differs.

---

## 🔧 Extending This

Future enhancements:
- Hook into **Box/Graph APIs** to preserve ACLs and retention labels.
- Add **AI-powered analysis service** (categorize stale/large files, recommend archive vs. keep).
- Wrap migration in a **Windows Task Scheduler job** or lightweight **service container**.
- Support multi-wave or sharded migrations for very large tenants.

---

## 🤝 Contributing

1. Clone this repo onto your Windows VM.  
2. Update paths in `run_migration.ps1` if your environment differs.  
3. Run migration and validate results.  
4. Open issues/PRs for improvements (automation, AI, logging).

---

## 📌 Notes

- This is **experimental infrastructure**, not a production-ready tool.  
- Logs and reports are crucial for auditing migrations — make sure they sync to OneDrive.  
- Always test with a **small dataset** before running on critical client folders.  
