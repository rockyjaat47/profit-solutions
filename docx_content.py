"""Parses client-files/compliance-payroll-content.txt (from the client's DOCX) into service data."""
import re
from pathlib import Path

def _slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def parse():
    L = [l.strip() for l in (Path(__file__).parent / "client-files/compliance-payroll-content.txt").read_text().splitlines()]
    def block(start, end):
        lines = L[start:end]
        svcs, intro, cur = [], [], None
        for ln in lines:
            if not ln:
                continue
            m = re.match(r"^(\d)\. (.+)$", ln)
            if m:
                cur = {"id": _slug(m.group(2)), "title": m.group(2), "sub": None, "blocks": []}
                svcs.append(cur); continue
            if cur is None:
                intro.append(ln); continue
            if cur["sub"] is None:
                cur["sub"] = ln; continue
            b = cur["blocks"]
            is_head = not ln.endswith(".") and len(ln) < 70
            if b and b[-1][0] == "h" and re.match(r"^[A-Z][A-Za-z ]{2,40}: ", ln):
                b[-1][2].append(ln); continue
            if is_head:
                b.append(["h", ln, []])
            elif b and b[-1][0] == "h" and len(ln) < 160:
                b[-1][2].append(ln)
            else:
                b.append(["p", ln])
        return intro, svcs
    ci = L.index("COMPLIANCE SERVICES"); pi = len(L) - 1 - L[::-1].index("PAYROLL SERVICES"); wi = L.index("WHY CHOOSE PRO-FIT SOLUTIONS?")
    comp_intro, comp = block(ci + 1, pi)
    pay_intro, pay = block(pi + 1, wi)
    why = [l.split(": ", 1) for l in L[wi + 2:wi + 8]]
    return {"comp_intro": comp_intro, "comp": comp, "pay_intro": pay_intro, "pay": pay,
            "why_lead": L[wi + 1], "why": why, "cta_title": L[wi + 8], "cta_text": L[wi + 9]}

if __name__ == "__main__":
    import json; d = parse()
    for k in ("comp", "pay"):
        for s in d[k]:
            print(s["id"], "|", s["sub"]); [print("   ", x[0], x[1][:60], len(x[2]) if x[0] == "h" else "") for x in s["blocks"]]
    print(d["comp_intro"][:1], d["pay_intro"][:1], d["why"], d["cta_title"])
