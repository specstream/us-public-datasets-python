// Read SpecStream's public data lists from TypeScript. Node 18+ (global fetch).
//   npx tsx specstreamData.ts /data/tenders
// describe() and sample() need no key; rows() needs SPECSTREAM_API_KEY and never spends more than maxCents.

const API = "https://api.specstream.ai";

export interface ListInfo {
  page: string;
  title: string;
  rows: number;
  columns: string[];
  price_cents: number;
  period: string;
  updated: string;
}

async function get(path: string, params: Record<string, string>, key?: string): Promise<Response> {
  const response = await fetch(`${API}${path}?${new URLSearchParams(params)}`, {
    headers: key ? { Authorization: `Bearer ${key}` } : {},
  });
  if (!response.ok) throw new Error(`${path}: ${response.status} ${await response.text()}`);
  return response;
}

export async function describe(page: string): Promise<ListInfo> {
  return (await (await get("/v1/data/lists", { page })).json()) as ListInfo;
}

// The 10 newest rows, free, as objects keyed by column.
export async function sample(page: string): Promise<Record<string, string>[]> {
  const text = await (await get("/v1/data/lists/sample", { page, format: "csv" })).text();
  const [header, ...lines] = parseCsv(text);
  return lines.filter((l) => l.length === header.length).map((l) => Object.fromEntries(header.map((h, i) => [h, l[i]])));
}

// With maxCents 0 the rows are priced and nothing is charged.
export async function rows(page: string, maxCents: number, since = "", cursor = ""): Promise<any> {
  const params: Record<string, string> = { page, max_cents: String(maxCents) };
  if (since) params.since = since;
  if (cursor) params.cursor = cursor;
  return (await get("/v1/data/lists/rows", params, process.env.SPECSTREAM_API_KEY)).json();
}

function parseCsv(text: string): string[][] {
  const out: string[][] = [];
  let row: string[] = [];
  let cell = "";
  let quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') { cell += '"'; i++; }
      else if (c === '"') quoted = false;
      else cell += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") { row.push(cell); cell = ""; }
    else if (c === "\n") { row.push(cell.replace(/\r$/, "")); out.push(row); row = []; cell = ""; }
    else cell += c;
  }
  if (cell || row.length) { row.push(cell); out.push(row); }
  return out;
}

const page = process.argv[2] || "/data/tenders";
(async () => {
  const info = await describe(page);
  console.log(`${info.title}: ${info.rows.toLocaleString("en-US")} rows, updated ${info.updated}`);
  console.table((await sample(page)).slice(0, 5));
})();
