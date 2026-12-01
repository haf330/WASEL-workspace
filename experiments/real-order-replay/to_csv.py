import csv
import sys
from pathlib import Path

import openpyxl

src, out = sys.argv[1], Path(sys.argv[2])
wb = openpyxl.load_workbook(src, read_only=True)
for ws in wb.worksheets:
    with open(out / f"{ws.title}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        n = 0
        for row in ws.iter_rows(values_only=True):
            w.writerow(["" if v is None else v for v in row])
            n += 1
    print(ws.title, n)
