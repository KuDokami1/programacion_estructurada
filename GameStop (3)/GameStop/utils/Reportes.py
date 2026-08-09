import os
from datetime import datetime

from reportlab.pdfgen import canvas
from openpyxl import Workbook


# Carpeta donde se guardarán los reportes
CARPETA_REPORTES = "reportes"

os.makedirs(CARPETA_REPORTES, exist_ok=True)


def obtener_nombre_archivo(nombre, extension):
    """
    Crea un nombre único usando fecha y hora.
    """
    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")

    return os.path.join(
        CARPETA_REPORTES,
        f"{nombre}_{fecha}.{extension}"
    )


# ==========================================================
# GENERAR TXT
# ==========================================================

def generar_txt(titulo, encabezados, filas, nombre="reporte"):

    try:

        archivo = obtener_nombre_archivo(nombre, "txt")

        with open(archivo, "w", encoding="utf-8") as txt:

            txt.write("=" * 60 + "\n")
            txt.write(titulo + "\n")
            txt.write("=" * 60 + "\n\n")

            # Encabezados
            txt.write(" | ".join(str(x) for x in encabezados))
            txt.write("\n")

            txt.write("-" * 60 + "\n")

            # Datos
            for fila in filas:

                txt.write(
                    " | ".join(str(x) for x in fila)
                )

                txt.write("\n")

        return archivo

    except Exception as error:

        raise Exception(
            f"No se pudo generar el archivo TXT: {error}"
        )


# ==========================================================
# GENERAR PDF
# ==========================================================

def generar_pdf(titulo, encabezados, filas, nombre="reporte"):

    try:

        archivo = obtener_nombre_archivo(nombre, "pdf")

        pdf = canvas.Canvas(archivo)

        # Título
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(50, 800, titulo)

        # Encabezados
        pdf.setFont("Helvetica-Bold", 10)

        y = 770

        encabezado_texto = " | ".join(
            str(x) for x in encabezados
        )

        pdf.drawString(
            50,
            y,
            encabezado_texto[:100]
        )

        y -= 20

        pdf.setFont("Helvetica", 10)

        # Filas
        for fila in filas:

            texto = " | ".join(
                str(x) for x in fila
            )

            pdf.drawString(
                50,
                y,
                texto[:100]
            )

            y -= 20

            # Nueva página
            if y < 50:

                pdf.showPage()

                pdf.setFont(
                    "Helvetica",
                    10
                )

                y = 800

        pdf.save()

        return archivo

    except Exception as error:

        raise Exception(
            f"No se pudo generar el archivo PDF: {error}"
        )


# ==========================================================
# GENERAR XLSX
# ==========================================================

def generar_xls(titulo, encabezados, filas, nombre="reporte"):

    try:

        archivo = obtener_nombre_archivo(
            nombre,
            "xlsx"
        )

        libro = Workbook()

        hoja = libro.active

        hoja.title = "Reporte"

        # Título
        hoja["A1"] = titulo

        # Encabezados
        for columna, encabezado in enumerate(
            encabezados,
            start=1
        ):

            hoja.cell(
                row=3,
                column=columna,
                value=encabezado
            )

        # Datos
        fila_excel = 4

        for fila in filas:

            for columna, dato in enumerate(
                fila,
                start=1
            ):

                hoja.cell(
                    row=fila_excel,
                    column=columna,
                    value=dato
                )

            fila_excel += 1

        libro.save(archivo)

        return archivo

    except Exception as error:

        raise Exception(
            f"No se pudo generar el archivo XLSX: {error}"
        )