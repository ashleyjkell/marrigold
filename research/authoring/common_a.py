"""Author A helpers: build spec/content|facts|scenarios JSON from Python dicts."""
import json
from pathlib import Path

WS = Path(__file__).resolve().parents[2]


def save(name, content=None, facts=None, scenarios=None):
    for sub, data in (("content", content), ("facts", facts), ("scenarios", scenarios)):
        if data is None:
            continue
        p = WS / "spec" / sub / f"{name}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"wrote {p.relative_to(WS)} ({len(data)})")


def item(site, id, type, title, library, author, created, blocks=None, *, modified=None, status="Approved",
         cls="Internal", cat="Report", summary="", version="1.0", approved_by=None, owner=None, tags=None, **kw):
    d = {"id": id, "type": type, "title": title, "site": site, "library": library, "category": cat,
         "author": author, "owner": owner or author, "created": created, "modified": modified or created,
         "version": version, "status": status, "classification": cls, "summary": summary}
    if approved_by and status == "Approved":
        d["approved_by"] = approved_by
    if tags:
        d["tags"] = tags
    if blocks is not None:
        d["blocks" if type in ("docx", "pdf", "scan", "page") else "slides" if type == "pptx" else "sheets"] = blocks
    d.update(kw)
    return d


def fact(id, cat, q, sql=None, fmt=None, answer=None, sources=(), notes=None):
    f = {"id": id, "category": cat, "question": q}
    if sql:
        f["sql"] = sql
        if fmt:
            f["format"] = fmt
    else:
        f["answer"] = answer
    f["sources"] = list(sources)
    if notes:
        f["notes"] = notes
    return f
