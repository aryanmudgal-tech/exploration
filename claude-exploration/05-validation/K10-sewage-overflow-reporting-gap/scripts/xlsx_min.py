"""Minimal, dependency-free .xlsx reader (standard library only).

Reads shared strings and worksheet cells with a streaming XML parser. Returns
raw cell values: strings, or numbers as float (Excel date serials stay numeric;
use excel_date()). Enough for flat tabular sheets; ignores styles and formulas.
"""
import zipfile, re, datetime
import xml.etree.ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RNS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def _col(ref):
    n = 0
    for ch in ref:
        if ch.isalpha():
            n = n * 26 + (ord(ch.upper()) - 64)
        else:
            break
    return n - 1


def excel_date(v):
    """Excel serial (1900 system) -> datetime, or None."""
    try:
        f = float(v)
    except Exception:
        return None
    if f < 20000 or f > 80000:
        return None
    return datetime.datetime(1899, 12, 30) + datetime.timedelta(days=f)


class Workbook:
    def __init__(self, path):
        self.z = zipfile.ZipFile(path)
        self.shared = []
        if "xl/sharedStrings.xml" in self.z.namelist():
            with self.z.open("xl/sharedStrings.xml") as f:
                for _, el in ET.iterparse(f):
                    if el.tag == NS + "si":
                        self.shared.append("".join(t.text or "" for t in el.iter(NS + "t")))
                        el.clear()
        wb = ET.parse(self.z.open("xl/workbook.xml")).getroot()
        rels = ET.parse(self.z.open("xl/_rels/workbook.xml.rels")).getroot()
        rmap = {r.get("Id"): r.get("Target") for r in rels}
        self.sheets = []
        for s in wb.iter(NS + "sheet"):
            tgt = rmap[s.get(RNS + "id")]
            tgt = tgt.lstrip("/")
            if not tgt.startswith("xl/"):
                tgt = "xl/" + tgt
            self.sheets.append((s.get("name"), tgt, s.get("state") or "visible"))

    def rows(self, sheet_name, max_rows=None):
        tgt = [t for n, t, _ in self.sheets if n == sheet_name][0]
        n = 0
        with self.z.open(tgt) as f:
            for _, el in ET.iterparse(f):
                if el.tag == NS + "row":
                    out = []
                    for c in el.iter(NS + "c"):
                        i = _col(c.get("r") or "")
                        t = c.get("t")
                        v = c.find(NS + "v")
                        if t == "s" and v is not None:
                            val = self.shared[int(v.text)]
                        elif t == "inlineStr":
                            val = "".join(x.text or "" for x in c.iter(NS + "t"))
                        elif v is not None and v.text is not None:
                            val = v.text
                            if t in (None, "n"):
                                try:
                                    val = float(val)
                                except ValueError:
                                    pass
                        else:
                            val = None
                        if i < 0:
                            i = len(out)
                        while len(out) < i:
                            out.append(None)
                        out.append(val)
                    el.clear()
                    if any(x not in (None, "") for x in out):
                        yield out
                        n += 1
                        if max_rows and n >= max_rows:
                            return
