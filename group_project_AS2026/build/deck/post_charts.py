"""Per-point and per-series chart styling that pptxgenjs cannot write: run after build_deck.js on the finished .pptx."""
import sys, zipfile, shutil, os, json
path = sys.argv[1]
DPT = '<c:dPt><c:idx val="{i}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/><c:spPr><a:solidFill><a:srgbClr val="FAC300"/></a:solidFill></c:spPr></c:dPt>'
def series(xml):
    parts = xml.split('<c:ser>'); return parts[0], parts[1:]
def highlight_point(xml, ser_idx, pt_idx):
    head, sers = series(xml); s = sers[ser_idx]; k = '<c:invertIfNegative val="0"/>'
    assert s.count(k) == 1; sers[ser_idx] = s.replace(k, k + DPT.format(i=pt_idx)); return head + ''.join('<c:ser>' + x for x in sers)
def line_style(xml, ser_idx, dash=None, width=None):
    head, sers = series(xml); s = sers[ser_idx]
    if dash: assert '<a:prstDash val="solid"/>' in s; s = s.replace('<a:prstDash val="solid"/>', f'<a:prstDash val="{dash}"/>', 1)
    if width: assert 'w="25400"' in s; s = s.replace('w="25400"', f'w="{width}"', 1)
    sers[ser_idx] = s; return head + ''.join('<c:ser>' + x for x in sers)
def error_bars(xml, ser_idx, rows):
    # custom +/- error bars (95% interval) on a bar series
    pt = lambda vals: '<c:numLit><c:formatCode>General</c:formatCode><c:ptCount val="%d"/>' % len(vals) + ''.join('<c:pt idx="%d"><c:v>%.4f</c:v></c:pt>' % (i, v) for i, v in enumerate(vals)) + '</c:numLit>'
    plus = [hi - c for _, c, lo, hi in rows]; minus = [c - lo for _, c, lo, hi in rows]
    eb = ('<c:errBars><c:errBarType val="both"/><c:errValType val="cust"/><c:noEndCap val="0"/><c:plus>' + pt(plus) + '</c:plus><c:minus>' + pt(minus) +
          '</c:minus><c:spPr><a:ln w="19050"><a:solidFill><a:srgbClr val="1F2A33"/></a:solidFill></a:ln></c:spPr></c:errBars>')
    head, sers = series(xml); s_ = sers[ser_idx]; assert s_.count('<c:cat>') == 1
    sers[ser_idx] = s_.replace('<c:cat>', eb + '<c:cat>'); return head + ''.join('<c:ser>' + x for x in sers)
ESG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(path)), "esg_ci.json")))
tmp = path + ".tmp"
with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename.startswith("ppt/charts/chart") and item.filename.endswith(".xml"):
            x = data.decode("utf-8")
            if "Naive forecast (training average)" in x: x = highlight_point(x, 2, 0)        # slide 4: naive forecast's test bar
            elif "Formation years from 2021" in x: x = error_bars(highlight_point(x, 0, 2), 0, ESG)  # slide 5: Europe from 2021 + 95% intervals
            elif "<c:lineChart>" in x: x = line_style(line_style(line_style(x, 1, dash="dash"), 2, width=38100), 3, width=38100)  # slide 6
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, path); print("charts styled")
