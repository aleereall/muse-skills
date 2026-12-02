# Excel Crypto Tracking Template with Data Validation Dropdowns

## Overview

The user wants a tracking spreadsheet for crypto tasks (testnet, whitelist, NFT mint,
airdrop). Every new task gets a row. The Excel file has dropdowns for Type and Status
columns, a status legend sheet with color coding, and auto-filter + freeze panes.

## File Location

`/root/crypto_tracking.xlsx`

## Sheet 1: "Crypto Tracking"

### Columns (A-J):
| Col | Header | Width | Notes |
|-----|--------|-------|-------|
| A | # | 5 | Row number |
| B | Project | 25 | Project name (user said "ganti ke project biar enak nyarinya") |
| C | Chain | 15 | Ethereum, Polygon, Base, etc. |
| D | Website/Project | 35 | URL or project link (replaces "Contract Address" per user request) |
| E | Type | 15 | **Dropdown**: Testnet, Retroactive, Waitlist, Whitelist, NFT Mint, Airdrop, Other |
| F | Wallet Count | 12 | Number of wallets used |
| G | Status | 12 | **Dropdown**: Pending, In Progress, Done, Failed, Cancelled |
| H | Deadline | 12 | Date if applicable |
| I | Date Added | 14 | When task was created |
| J | Notes | 35 | Free text |

### Formatting:
- Header: Arial 11 bold white on dark blue (#1F4E79)
- Body: Arial 10, thin borders all cells
- Freeze panes at A2 (header always visible)
- Auto-filter on A1:J1

## Sheet 2: "Status Legend"

| Status | Color | Meaning |
|--------|-------|---------|
| Pending | #FFF2CC (yellow) | Belum dieksekusi |
| In Progress | #BDD7EE (blue) | Sedang dikerjakan |
| Done | #C6EFCE (green) | Selesai |
| Failed | #FFC7CE (red) | Gagal / error |
| Cancelled | #D9D9D9 (gray) | Dibatalkan |

## openpyxl Code Pattern

```python
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

wb = Workbook()
ws = wb.active
ws.title = "Crypto Tracking"

header_font = Font(name="Arial", size=11, bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin"),
)

headers = ["#", "Project", "Chain", "Website/Project", "Type", "Wallet Count",
           "Status", "Deadline", "Date Added", "Notes"]
for col, h in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_align
    cell.border = thin_border

# Column widths
widths = [5, 25, 15, 35, 15, 12, 12, 12, 14, 35]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[chr(64+i)].width = w

ws.freeze_panes = "A2"
ws.auto_filter.ref = "A1:J1"

# Type dropdown (column E)
dv_type = DataValidation(
    type="list",
    formula1='"Testnet,Retroactive,Waitlist,Whitelist,NFT Mint,Airdrop,Other"',
    allow_blank=True,
)
dv_type.prompt = "Pilih type garapan"
dv_type.promptTitle = "Type"
ws.add_data_validation(dv_type)
dv_type.add("E2:E1000")

# Status dropdown (column G)
dv_status = DataValidation(
    type="list",
    formula1='"Pending,In Progress,Done,Failed,Cancelled"',
    allow_blank=True,
)
dv_status.prompt = "Pilih status"
dv_status.promptTitle = "Status"
ws.add_data_validation(dv_status)
dv_status.add("G2:G1000")

# Status Legend sheet
ws2 = wb.create_sheet("Status Legend")
# ... (see full code in session history)

wb.save("/root/crypto_tracking.xlsx")
```

## Key Gotchas

- `DataValidation` must be added to the worksheet via `ws.add_data_validation(dv)` 
  BEFORE calling `dv.add("E2:E1000")` — or the dropdown won't appear.
- `showDropDown=False` in DataValidation actually MEANS "show the dropdown arrow" 
  (openpyxl inverts the Excel API's naming). Leave it as default.
- Formula1 for list validation uses comma-separated values inside double quotes:
  `'"Testnet,Retroactive,Waitlist,Whitelist"'` — note the outer single quotes 
  are Python string delimiters, inner double quotes are the Excel formula.
- Data validation ranges should extend well beyond current data (e.g. E2:E1000) 
  so new rows automatically get the dropdown.
