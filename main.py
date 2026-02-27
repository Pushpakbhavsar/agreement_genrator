from fastapi import FastAPI, Request, Form
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime
import os
import json

from contract import client_contract_pdf

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI(title="Clear Debtway Contract Generator")

app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))


@app.get("/", response_class=HTMLResponse)
async def show_form(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})


@app.post("/generate-pdf")
async def generate_pdf(
    request: Request,
    notice_date: str = Form(...),
    customer_name: str = Form(...),
    address: str = Form(...),
    email: str = Form(...),
    pan: str = Form(...),
    dob: str = Form(...),
    phone: str = Form(...),
    start_date: str = Form(...),
    ann_d_date: str = Form(...),
    ann_e_date: str = Form(...),
    ann_f_date: str = Form(...),
    loan_data: str = Form(...),  # JSON string of loan rows
):
    try:
        # Parse dates
        notice_date_dt = datetime.strptime(notice_date, "%Y-%m-%d")
        dob_dt = datetime.strptime(dob, "%Y-%m-%d")
        start_date_dt = datetime.strptime(start_date, "%Y-%m-%d")
        ann_d_dt = datetime.strptime(ann_d_date, "%Y-%m-%d")
        ann_e_dt = datetime.strptime(ann_e_date, "%Y-%m-%d")
        ann_f_dt = datetime.strptime(ann_f_date, "%Y-%m-%d")

        # Parse loan rows from JSON
        loan_rows = json.loads(loan_data)
        # loan_rows format: [["Bank Name", "LoanType", "Amount"], ...]

        file_path = client_contract_pdf(
            notice_date=notice_date_dt,
            customer_name=customer_name,
            address=address,
            email=email,
            PAN=pan,
            Date_of_Birth=dob_dt,
            phone=phone,
            start_date=start_date_dt,
            ann_d_exe_date=ann_d_dt,
            ann_e_exe_date=ann_e_dt,
            ann_f_exe_date=ann_f_dt,
            loan_rows=loan_rows,
        )

        return FileResponse(
            path=file_path,
            media_type="application/pdf",
            filename=f"contract_{customer_name.replace(' ', '_')}.pdf"
        )

    except Exception as e:
        return HTMLResponse(
            content=f"""
            <html><body style="font-family:sans-serif;padding:40px;text-align:center;">
                <h2 style="color:red;">Error generating PDF</h2>
                <p>{str(e)}</p>
                <a href="/" style="color:#2563eb;">&#8592; Go Back</a>
            </body></html>
            """,
            status_code=500
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
