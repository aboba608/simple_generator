from django.shortcuts import render
import qrcode
from io import BytesIO
import base64
from barcode import Code128, EAN13
from barcode.writer import ImageWriter

def index(request):
    return render(request, 'index.html')


# -----------------------------
#  QR GENERATOR
# -----------------------------
def qr_page(request):
    qr_image = None

    if request.method == "POST":
        text = request.POST.get("text")

        qr = qrcode.make(text)
        buffer = BytesIO()
        qr.save(buffer, format="PNG")
        qr_bytes = buffer.getvalue()
        qr_image = base64.b64encode(qr_bytes).decode()

    return render(request, 'qr.html', {"qr_image": qr_image})


# -----------------------------
#  BARCODE GENERATOR
# -----------------------------
def barcode_page(request):
    barcode_image = None
    error = None

    if request.method == "POST":
        text = request.POST.get("text")
        barcode_type = request.POST.get("type")

        try:
            buffer = BytesIO()

            if barcode_type == "ean13":
                # EAN13 must contain exactly 12 digits
                if not text.isdigit() or len(text) != 12:
                    raise ValueError("EAN13 должен содержать ровно 12 цифр")
                barcode = EAN13(text, writer=ImageWriter())
            else:
                barcode = Code128(text, writer=ImageWriter())

            barcode.write(buffer)
            barcode_image = base64.b64encode(buffer.getvalue()).decode()

        except Exception as e:
            error = str(e)

    return render(request, 'barcode.html', {
        "barcode_image": barcode_image,
        "error": error
    })
