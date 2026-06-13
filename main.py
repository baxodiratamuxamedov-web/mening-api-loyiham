from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

kurslar_bazasi = [
    {"nomi": "Python", "narxi": "500 000 so'm"},
    {"nomi": "Frontend", "narxi": "600 000 so'm"}
]

# 1. HTML sahifani 8000-portda ko'rsatish
@app.get("/", response_class=HTMLResponse)
def bosh_sahifa():
    html_kod = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Kurslar API boshqaruvi</title>
        <style>
            body { font-family: sans-serif; background-color: #f4f7f6; padding: 40px; display: flex; flex-direction: column; align-items: center; }
            .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); width: 400px; }
            input, button { width: 100%; padding: 10px; margin-top: 10px; border-radius: 5px; border: 1px solid #ccc; box-sizing: border-box; }
            button { background-color: #4CAF50; color: white; font-weight: bold; cursor: pointer; border: none; }
            button:hover { background-color: #45a049; }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Yangi kurs qo'shish</h2>
            <form action="/kurs-qush" method="POST">
                <input type="text" name="kurs_nomi" placeholder="Kurs nomi" required>
                <input type="text" name="kurs_narxi" placeholder="Kurs narxi" required>
                <button type="submit">API'ga yuborish</button>
            </form>
        </div>
    </body>
    </html>
    """
    return html_kod

# 2. Ma'lumotni qabul qilib oluvchi POST manzili
@app.post("/kurs-qush")
def kurs_qush(kurs_nomi: str = Form(...), kurs_narxi: str = Form(...)):
    yangi_kurs = {"nomi": kurs_nomi, "narxi": kurs_narxi}
    kurslar_bazasi.append(yangi_kurs)
    return {"status": "Muvaffaqiyatli qo'shildi", "barcha_kurslar": kurslar_bazasi}