from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import os

from model import KMeans
from pdfutils import generate_pdf

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

RESULT_CACHE = []

@app.post("/clustering")
async def clustering(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)

    
    features = [
        "Revenue_Growth",
        "Net_Profit_margin",
        "Return_On_Assets",
        "Return_on_Equity",
        "Current_Ratio",
        "Liabilitas"
    ]

    for col in features:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace(",", ".", regex=False)
            .astype(float)
        )

    X = df[features].astype(float).values

    model = KMeans(n_clusters=3)
    labels = model.fit(X)

    kategori_map = {
        0: "Kurang Stabil",
        1: "Cukup Stabil",
        2: "Stabil"
    }

    global RESULT_CACHE
    RESULT_CACHE = []

    for i, row in df.iterrows():
        RESULT_CACHE.append({
            "nama": row["Nama_Perusahaan"],  
            "cluster": int(labels[i]),
            "kategori": kategori_map[int(labels[i])]
        })

    return {"data": RESULT_CACHE}


@app.get("/download-pdf")
def download_pdf():
    filename = "temp/hasil_clustering.pdf"
    os.makedirs("temp", exist_ok=True)

    generate_pdf(RESULT_CACHE, filename)

    return FileResponse(
        path=filename,
        media_type="application/pdf",
        filename="Laporan_Clustering_Perusahaan.pdf",
        headers={
            "Content-Disposition": "attachment; filename=Laporan_Clustering_Perusahaan.pdf"
        }
    )
