#!/usr/bin/env python3
"""
Generate Excel tracking file for crypto farming ops.
Creates /root/crypto_tracking.xlsx with dropdowns and color-coded status.

Run: python3 scripts/create_tracking_excel.py
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

wb = Workbook()
ws = wb.active
ws.title = "Crypto Tracking"

header_font = Font(name="Arial", size=11, bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
thin_border = Border(left=Side(style="thin"), right=Side(style="thin"), top=Side(style="thin"), bottom=Side(style="thin"))

headers = ["#", "Project", "Chain", "Website/Project", "Type", "Wallet Count", "Status", "Deadline", "Date Added", "Notes"]
for col, h in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_align
    cell.border = thin_border

widths = [5, 25, 15, 35, 15, 12, 12, 12, 14, 35]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[chr(64+i)].width = w

ws.freeze_panes = "A2"
ws.auto_filter.ref = "A1:J1"

template_font = Font(name="Arial", size=10)
for col in range(1, len(headers)+1):
    cell = ws.cell(row=2, column=col)
    cell.font = template_font
    cell.border = thin_border
    cell.alignment = Alignment(vertical="center", wrap_text=True)

# Type dropdown
dv_type = DataValidation(type="list", formula1='"Testnet,Retroactive,Waitlist,Whitelist,NFT Mint,Airdrop,Other"', allow_blank=True)
dv_type.prompt = "Pilih type garapan"
dv_type.promptTitle = "Type"
ws.add_data_validation(dv_type)
dv_type.add("E2:E1000")

# Status dropdown
dv_status = DataValidation(type="list", formula1='"Pending,In Progress,Done,Failed,Cancelled"', allow_blank=True)
dv_status.prompt = "Pilih status"
dv_status.promptTitle = "Status"
ws.add_data_validation(dv_status)
dv_status.add("G2:G1000")

# Status legend sheet
ws2 = wb.create_sheet("Status Legend")
ws2["A1"] = "Status"
ws2["B1"] = "Warna"
ws2["C1"] = "Arti"
for c in ["A1","B1","C1"]:
    ws2[c].font = header_font
    ws2[c].fill = header_fill
    ws2[c].alignment = header_align
    ws2[c].border = thin_border

legend = [
    ("Pending", "FFF2CC", "Belum dieksekusi"),
    ("In Progress", "BDD7EE", "Sedang dikerjakan"),
    ("Done", "C6EFCE", "Selesai"),
    ("Failed", "FFC7CE", "Gagal / error"),
    ("Cancelled", "D9D9D9", "Dibatalkan"),
]
for i, (status, color, desc) in enumerate(legend, 2):
    ws2.cell(row=i, column=1, value=status).font = template_font
    ws2.cell(row=i, column=2, value="").fill = PatternFill(start_color=color, end_color=color, fill_type="solid")
    ws2.cell(row=i, column=3, value=desc).font = template_font
    for col in [1,2,3]:
        ws2.cell(row=i, column=col).border = thin_border

ws2.column_dimensions["A"].width = 15
ws2.column_dimensions["B"].width = 10
ws2.column_dimensions["C"].width = 30

wb.save("/root/crypto_tracking.xlsx")
print("OK: /root/crypto_tracking.xlsx created")
