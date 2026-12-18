import json
import os
import uuid
from html import escape
from pathlib import Path
from contextlib import closing

import mysql.connector as sql
from dotenv import load_dotenv
from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
import core

load_dotenv()
app = FastAPI(title="PartWitness")


class RequestData(BaseModel):
    data: str = Field(min_length=1, max_length=2000)
    ai: bool = False


def database(query, args):
    try:
        with closing(sql.connect(host=os.getenv("DB_HOST","127.0.0.1"),
                     port=int(os.getenv("DB_PORT","3306")), user=os.environ["DB_USER"],
                     password=os.environ["DB_PASSWORD"], database="PartWitness".lower(),
                     connection_timeout=4)) as conn:
            with closing(conn.cursor()) as cursor:
                cursor.execute(Path(__file__).with_name("schema.sql").read_text())
                cursor.execute(query,args)
                row = cursor.fetchone() if cursor.with_rows else None
                conn.commit()
                return row
    except (sql.Error, KeyError, ValueError):
        raise HTTPException(503,"Check MySQL settings and database access.") from None


@app.post("/runs")
def run(body: RequestData):
    try:
        report = core.analyze(body.data,body.ai)
    except ValueError as exc:
        raise HTTPException(422,str(exc))
    except RuntimeError as exc:
        raise HTTPException(503,str(exc))
    key = uuid.uuid4().hex
    database("INSERT INTO runs(id,report) VALUES (%s,%s)",(key,json.dumps(report)))
    return {"id":key,"report":report}


@app.get("/runs/{key}")
def history(key: uuid.UUID):
    row = database("SELECT report FROM runs WHERE id=%s",(key.hex,))
    if not row:
        raise HTTPException(404,"Unknown report")
    return json.loads(row[0])


def display(report):
    if not isinstance(report,dict):
        return escape(str(report))
    return "<dl>"+"".join(f"<dt>{escape(k)}</dt><dd>{display(v)}</dd>" for k,v in report.items())+"</dl>"


@app.get("/",response_class=HTMLResponse)
def home():
    return page(core.sample)


def page(data, result="", ai=False):
    toggle = ""
    if hasattr(core,"classify"):
        toggle = f'<label><input type=checkbox name=ai {"checked" if ai else ""}> Use language model · may take 100s</label>'
    return HTMLResponse(f"""<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>PartWitness</title>
<style>
*{{box-sizing:border-box}}body{{margin:auto;max-width:1060px;padding:4vw;color:#153342;background:#f6f7f2;font:17px/1.5 system-ui}}
header{{border-bottom:2px solid;padding-bottom:16px;font-weight:bold}}a{{color:#006861}}header a{{float:right}}
h1{{font: bold clamp(32px,5vw,54px) Georgia;margin-bottom:12px}}p{{max-width:670px}}
main{{display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:32px}}
textarea{{font:16px/1.7 monospace;width:100%;padding:14px;border:1px solid #8ba49e;border-radius:6px;display:block;margin:10px 0}}
button{{display:block;background:#006861;color:white;padding:13px 26px;border:0;border-radius:5px;font:bold 16px system-ui;margin:18px 0}}
section{{background:#e4efe9;padding:22px;overflow-wrap:anywhere;border-top:4px solid #006861}}
dt{{font-weight:600}}dd{{margin:0 0 12px}}dl dl{{border-left:2px solid #99bcb0;padding-left:12px;font-size:15px}}
@media(max-width:740px){{main{{grid-template-columns:100%}}}}
</style><header><a href=/docs>API docs ↗</a>PartWitness &nbsp; / &nbsp; Operations</header>
<h1>{core.title}</h1><p>{core.hint}</p>
<main><form method=post onsubmit="this.querySelector('button').textContent='Checking…'">
<label><b>Working data</b><textarea name=data rows=9 maxlength=2000 required>{escape(data)}</textarea></label>{toggle}
<button>Run analysis →</button><a href="/">Restore example</a><p><small>Use fictional records only. Demo reports reset on restart. Analysis stays on this server.</small></p></form>
<section><b>Analysis</b>{result or '<p>Run the example or edit the data to see your report.</p>'}</section></main></html>""")


@app.post("/",response_class=HTMLResponse)
def submit(data:str=Form(...,max_length=2000),ai:bool=Form(False)):
    try:
        item = run(RequestData(data=data,ai=ai))
        return page(data,display(item["report"])+f'<a href="/runs/{item["id"]}">Saved JSON report</a>',ai)
    except HTTPException as exc:
        response = page(data,f'<p role=alert>{escape(exc.detail)}</p>',ai)
        response.status_code = exc.status_code
        return response


