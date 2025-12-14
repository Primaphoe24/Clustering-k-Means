from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_pdf(data, filename):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    y = height - 50

    # Judul
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, "Laporan Hasil Clustering Perusahaan")
    y -= 30

    # Isi
    c.setFont("Helvetica", 10)
    for i, item in enumerate(data, start=1):
        text = f"{i}. {item['nama']} - Cluster {item['cluster']} ({item['kategori']})"
        c.drawString(40, y, text)
        y -= 15

        if y < 40:
            c.showPage()
            c.setFont("Helvetica", 10)
            y = height - 40

    c.save()
