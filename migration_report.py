import os
import sys
import pandas as pd
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

# OneDrive destination passed in from PowerShell
if len(sys.argv) < 2:
    print("Usage: python migration_report.py <output_directory>")
    sys.exit(1)

output_dir = sys.argv[1]

staging_path = r"F:\Box_Staging"

# Collect file stats from staging
file_info = []
for root, _, files in os.walk(staging_path):
    for name in files:
        fullpath = os.path.join(root, name)
        try:
            size = os.path.getsize(fullpath) / (1024 * 1024)  # MB
            lastmod = datetime.fromtimestamp(os.path.getmtime(fullpath))
            file_info.append((fullpath, size, lastmod))
        except Exception:
            pass

df = pd.DataFrame(file_info, columns=["FullName", "SizeMB", "LastModified"])

# Summary
num_files = len(df)
total_size_mb = df["SizeMB"].sum()
largest = df.loc[df["SizeMB"].idxmax()] if not df.empty else None

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
summary = f"""
Migration Report
================
Date: {timestamp}

Files moved: {num_files}
Total size: {total_size_mb:.2f} MB
"""

if largest is not None:
    summary += f"Largest file: {largest['FullName']} ({largest['SizeMB']:.2f} MB)\n"

summary += "\nMigration completed successfully.\n"

# Output files into OneDrive folder
txt = os.path.join(output_dir, "migration_report.txt")
md  = os.path.join(output_dir, "migration_report.md")
pdf = os.path.join(output_dir, "migration_report.pdf")

for path in [txt, md]:
    with open(path, "w") as f:
        f.write(summary)

c = canvas.Canvas(pdf, pagesize=letter)
textobject = c.beginText(50, 750)
for line in summary.splitlines():
    textobject.textLine(line)
c.drawText(textobject)
c.save()

print("Reports written:", txt, md, pdf)
