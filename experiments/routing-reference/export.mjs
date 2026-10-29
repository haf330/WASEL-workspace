// Render/export the local JSON reference with the bundled artifact-tool runtime.
import fs from 'node:fs/promises';
import path from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire(path.resolve(process.cwd(), 'node_modules/.resolver.cjs'));
const { FileBlob, SpreadsheetFile, Workbook } = require('@oai/artifact-tool');
const [mode, inputPath, outputDir] = process.argv.slice(2);
await fs.mkdir(outputDir, { recursive: true });

if (mode === 'inspect-source') {
  const source = await SpreadsheetFile.importXlsx(await FileBlob.load(inputPath));
  console.log((await source.inspect({ kind: 'region', sheetId: 'Area to route',
    range: 'A1:G5', maxChars: 1200 })).ndjson);
  const image = await source.render({ sheetName: 'Area to route', range: 'A1:G7', scale: 1 });
  await fs.writeFile(path.join(outputDir, 'source-preview.png'), new Uint8Array(await image.arrayBuffer()));
} else if (mode === 'build') {
  const data = JSON.parse(await fs.readFile(inputPath, 'utf8'));
  const fields = ['area', 'area_context', 'service', 'branch_id', 'branch_name', 'route_id', 'route_name'];
  const headers = ['Area', 'Legacy group', 'Service', 'Warehouse code', 'Warehouse', 'Route ID', 'Route name'];
  const values = data.assignments.map(row => fields.map(field => row[field]));
  const wb = Workbook.create();
  const sheet = wb.worksheets.add('Routing reference');
  const last = values.length + 7;
  sheet.showGridLines = false;
  sheet.getRange(`A1:G${last}`).format.font = { name: 'Arial', size: 10 };
  sheet.getRange('A1').values = [['WASEL routing test reference v1']];
  sheet.getRange('A1').format.font = { name: 'Arial', size: 14, bold: true };
  sheet.getRange('A2').values = [['Owner-curated test data. Company approval and geographic accuracy are unverified.']];
  sheet.getRange('A3').values = [['Source: Talabetak_Route_Plan_v7.xlsx, Area to route. Original unchanged.']];
  sheet.getRange('A4').values = [[`${data.counts.retained_areas} areas; ${values.length} assignments. Excluded all 248 flagged areas; kept the lowest-numbered normal route.`]];
  sheet.getRange('A5').values = [['Test assumption: total order weight >10 kg is bulky; positive weight <=10 kg is normal. Coverage is partial.']];
  sheet.getRange('A1:G5').format.rowHeight = 22;
  sheet.getRange('A7:G7').values = [headers];
  sheet.getRange(`A8:G${last}`).values = values;
  const table = sheet.tables.add(`A7:G${last}`, true, 'RoutingReference');
  table.style = 'TableStyleLight9';
  table.showFilterButton = true;
  const widths = { A: 56, B: 20, C: 12, D: 18, E: 19, F: 12, G: 60 };
  for (const [column, width] of Object.entries(widths)) {
    sheet.getRange(`${column}7:${column}${last}`).format.columnWidth = width;
  }
  sheet.getRange(`A7:G${last}`).format.verticalAlignment = 'center';
  sheet.getRange(`A8:G${last}`).format.wrapText = true;
  sheet.getRange(`A8:G${last}`).format.rowHeight = 30;
  // Long bilingual labels and route descriptions need more than one text line.
  values.forEach((row, index) => {
    const lines = Math.max(Math.ceil(row[0].length / 48), Math.ceil(row[6].length / 52));
    if (lines > 1) sheet.getRange(`A${index + 8}:G${index + 8}`).format.rowHeight = lines * 15 + 10;
  });
  sheet.getRange('A7:G7').format = { fill: '#243B53',
    font: { name: 'Arial', size: 10, bold: true, color: '#FFFFFF' },
    horizontalAlignment: 'center', rowHeight: 26, wrapText: true };
  sheet.freezePanes.freezeRows(7);
  sheet.freezePanes.freezeColumns(1);
  wb.recalculate();
  console.log((await wb.inspect({ kind: 'region', sheetId: sheet.name,
    range: 'A7:G11', maxChars: 1800 })).ndjson);
  console.log((await wb.inspect({ kind: 'match',
    searchTerm: '#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',
    options: { useRegex: true, maxResults: 20 }, maxChars: 500 })).ndjson);
  const longest = values.reduce((best, row, index) => row[0].length > values[best][0].length ? index : best, 0) + 8;
  const bulky = values.findIndex(row => row[2] === 'bulky') + 8;
  const ranges = {
    top: 'A1:G14',
    longest: `A${Math.max(7, longest - 1)}:G${Math.min(last, longest + 2)}`,
    bulky: `A${Math.max(7, bulky - 1)}:G${Math.min(last, bulky + 3)}`,
    bottom: `A${last - 4}:G${last}`,
  };
  for (const [label, range] of Object.entries(ranges)) {
    const preview = await wb.render({ sheetName: sheet.name, range, scale: 1.3 });
    await fs.writeFile(path.join(outputDir, `preview-${label}.png`), new Uint8Array(await preview.arrayBuffer()));
  }
  const file = await SpreadsheetFile.exportXlsx(wb);
  await file.save(path.join(outputDir, `${data.version}.xlsx`));
  console.log(JSON.stringify({ rows: values.length, sheet: sheet.name, lastRow: last, ranges }));
} else {
  throw new Error('Use inspect-source SOURCE_XLSX OUTPUT_DIR or build DATA_JSON OUTPUT_DIR');
}
