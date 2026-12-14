from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import Table, TableStyle
from IPython.display import IFrame, display
from reportlab.platypus import Table, TableStyle, Paragraph
from reportlab.lib.styles import ParagraphStyle
import os
from database import create_filename_pdf
from pathlib import Path
import json

def create_pdf(json_path):
    with open (json_path, "r", encoding= "utf-8") as file:
        invoice_data = json.load(file)

    

    filename = create_filename_pdf(invoice_data=invoice_data)
    BASE_DIR = Path(__file__).resolve().parent
    OUTPUT_DIR = BASE_DIR.joinpath("output_invoice_pdf")
     # Create output folder
    OUTPUT_DIR.mkdir(parents=True , exist_ok=True)
    pdf_file_path = OUTPUT_DIR.joinpath(filename)
    LOGO_PATH = BASE_DIR.joinpath("assets","LOGONEW.png")
    SEAL_PATH = BASE_DIR.joinpath("assets","bitmap.png")
    # A4 page dimensions
    PAGE_WIDTH, PAGE_HEIGHT = A4

   

    # Create PDF canvas
    pdf = canvas.Canvas(
       str(pdf_file_path),
        pagesize=A4
    )

    # Set white page background
    pdf.setFillColor(colors.white)
    pdf.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
    # Header background
    pdf.setFillColor(colors.HexColor("#DCEB65"))

    header_height = 100

    pdf.rect(
        0,
        PAGE_HEIGHT - header_height,
        PAGE_WIDTH,
        header_height,
        fill=1,
        stroke=0
    )


    # Insert company logo
    pdf.drawImage(
        str(LOGO_PATH),
        0,
        PAGE_HEIGHT - 125,
        width=150,
        height=150,
        preserveAspectRatio=True,
        anchor="c",
        mask="auto"
    )



    # Company information section

    info_x = 200
    info_y = PAGE_HEIGHT - 20

    # Company name
    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(info_x, info_y, "M/S ABHISHEK MONARCH EMMANUAL")

    # Factory address
    pdf.setFont("Helvetica", 9)
    pdf.drawString(
        info_x,
        info_y - 20,
        "Plot No. 13, Industrial Park, Alcohol Plant, Ratlam - 457001, M.P."
    )

    # Contact numbers
    pdf.drawString(
        info_x,
        info_y - 35,
        "Sales: +91-95893-72312  |  Manufacturing: +91-98932-23203"
    )

    # Email
    pdf.drawString(
        info_x,
        info_y - 50,
        "sales@ataladhesives.com | manufacturing@ataladhesives.com"
    )

    # Website
    pdf.drawString(
        info_x,
        info_y - 65,
        "www.ataladhesives.com"
    )

    # Right column - Invoice details

    invoice_x = 420
    invoice_y = PAGE_HEIGHT - 125

    # Tax Invoice heading
    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(invoice_x, invoice_y, "Tax Invoice")

    # Invoice number label
    pdf.setFont("Helvetica", 10)
    pdf.drawString(invoice_x, invoice_y - 25, "Invoice No. :")

    # Billing date label
    pdf.drawString(invoice_x, invoice_y - 45, "Billing Date :")
    # Reserved positions for dynamic values

    invoice_number_x = 510
    invoice_number_y = invoice_y - 25

    billing_date_x = 510
    billing_date_y = invoice_y - 45

    # Temporary placeholder values

    pdf.setFillColor(colors.HexColor("#555555"))
    pdf.setFont("Helvetica-Bold", 10)

    pdf.drawString(invoice_number_x, invoice_number_y,str( invoice_data["invoice_number"]))
    pdf.drawString(billing_date_x, billing_date_y,str(invoice_data["billing_date"]))
    # right side and left side left side template is above just 
    # Vertical divider between left and right columns

    pdf.setStrokeColor(colors.HexColor("#B0B0B0"))
    pdf.setLineWidth(0.7)

    pdf.line(
        330,
        PAGE_HEIGHT - 100,
        330,
        PAGE_HEIGHT - 250
    )
    # Left column - Company details

    left_x = 18
    left_y = PAGE_HEIGHT - 125

    # Company brand name
    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 17)
    pdf.drawString(left_x, left_y, "ATAL ADHESIVES")

    # Address
    pdf.setFont("Helvetica-Bold", 9)
    pdf.drawString(left_x, left_y - 35, "Add. :")

    pdf.setFont("Helvetica", 9)
    pdf.drawString(left_x + 120, left_y - 35,
                "Plot no. 13, Industrial Park,")

    pdf.drawString(left_x + 120, left_y - 50,
                "Alcohol Plant Ratlam - 457001, M.P.")

    # UDYAM registration
    pdf.setFont("Helvetica-Bold", 9)
    pdf.drawString(left_x, left_y - 75, "UDYAM Reg. :")

    pdf.setFont("Helvetica", 9)
    pdf.drawString(left_x + 120, left_y - 75,
                "UDYAM-MP-37-0019893")

    # GST number
    pdf.setFont("Helvetica-Bold", 9)
    pdf.drawString(left_x, left_y - 95, "GST No. :")

    pdf.setFont("Helvetica-Bold", 9)
    pdf.drawString(left_x + 120, left_y - 95,
                "23ABZPE9669H1ZX")

    # PAN number
    pdf.setFont("Helvetica-Bold", 9)
    pdf.drawString(left_x, left_y - 115, "PAN No. :")

    pdf.setFont("Helvetica", 9)
    pdf.drawString(left_x + 120, left_y - 115,
                "ABZPE9669H")
    # Billed To / Shipped To header

    pdf.setFillColor(colors.HexColor("#000000"))

    pdf.rect(
        0,       # X position
        569,      # Y position
        PAGE_WIDTH,      # Width
        30,       # Height
        fill=1,
        stroke=0
    )
    # White headings inside navy rectangle

    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 15)

    pdf.drawString(0, 579, "BILLED TO")
    pdf.drawString(500, 579, "SHIPPED TO")

    # BILLED TO - Dummy customer information

    billed_x = 5
    billed_y = 555

    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(billed_x, billed_y, str(invoice_data["customer_name"]))

    pdf.setFont("Helvetica", 9)

    pdf.drawString(billed_x, billed_y - 20, "To :")
    pdf.drawString(billed_x + 65, billed_y - 20, invoice_data["company_name"])

    pdf.drawString(billed_x, billed_y - 38, "Add. :")
    pdf.drawString(billed_x + 65, billed_y - 38,
                invoice_data["customer_address_1"])

    pdf.drawString(billed_x + 65, billed_y - 51,
                invoice_data["customer_address_2"])

    pdf.drawString(billed_x, billed_y - 69, "Ph. :")
    pdf.drawString(billed_x + 65, billed_y - 69,
                invoice_data["customer_phone"])

    pdf.drawString(billed_x, billed_y - 87, "GST No. :")
    pdf.drawString(billed_x + 65, billed_y - 87,
                invoice_data["customer_gstin"])


    # SHIPPED TO - Dummy delivery information

    shipped_x = 350
    shipped_y = 555

    pdf.setFont("Helvetica-Bold", 10)
    pdf.drawString(shipped_x, shipped_y,
                invoice_data["freight_line_1"])

    pdf.drawString(shipped_x, shipped_y - 13,
                invoice_data["freight_line_2"])

    pdf.setFont("Helvetica", 9)

    pdf.drawString(shipped_x, shipped_y - 33, "To :")
    pdf.drawString(shipped_x + 45, shipped_y - 33,
                invoice_data["shipping_recipient"])

    pdf.drawString(shipped_x, shipped_y - 51, "Add. :")
    pdf.drawString(shipped_x + 45, shipped_y - 51,
                invoice_data["shipping_address"])

    pdf.drawString(shipped_x, shipped_y - 69, "POC :")
    pdf.drawString(shipped_x + 45, shipped_y - 69,
                invoice_data["shipping_poc"])

    pdf.drawString(shipped_x, shipped_y - 87, "POC Ph. :")
    pdf.drawString(shipped_x + 45, shipped_y - 87,
                invoice_data["shipping_phone"])

    # Grey vertical divider between customer columns

    pdf.setStrokeColor(colors.HexColor("#A6A6A6"))
    pdf.setLineWidth(0.7)

    pdf.line(
        330,  # X position
        480,  # Bottom
        330,  # Same X position
        550   # Top
    )
    # Thick black horizontal separator

    pdf.setStrokeColor(colors.black)
    pdf.setLineWidth(5)

    pdf.line(
        0, 460,
        PAGE_WIDTH, 460
    )

    # Thin grey separator

    pdf.setStrokeColor(colors.HexColor("#777777"))
    pdf.setLineWidth(0.8)

    pdf.line(
        10, 453,
        PAGE_WIDTH - 10, 453
    )
    # Product table - Column headings

    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 9)

    heading_style = ParagraphStyle(
        "Heading",
        fontName="Helvetica-Bold",
        fontSize=9,
        alignment=1,
        leading=11
    )

    data = [
        [
            "ITEM",
            "HSN/SAC CODE",
            "QTY. (BAGS)",
            Paragraph("PRICE /<br/>UNIT", heading_style),
            "AMOUNT",
            "GST RATE"
        ]
    ]

    for product in invoice_data["products"]:
        quantity = product["Qty. (Bags)"]
        price = product["Price / Unit (₹)"]
        amount = quantity * price

        data.append([
            product["Item"],
            product["HSN/SAC Code"],
            str(quantity),
            f"{price:.2f}",
            f"{amount:,.2f}",
            f'{product["GST Rate (%)"]:.0f}%'
        ])


    row_heights = [40, 32, 32, 32, 32]
    col_widths = [220, 80, 70, 95, 80, 50]

    table = Table(
        data,
        colWidths=col_widths,
        rowHeights=row_heights
    )

    #TAble Styling 
    table.setStyle(TableStyle([
        # Heading row
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E6E6E6")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

        # Product rows
        ("BACKGROUND", (0, 1), (-1, -1), colors.white),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),

        # General formatting
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

        # Left align product names
        ("ALIGN", (0, 1), (0, -1), "LEFT"),

        # Cell boundaries
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#B7B7B7")),

        # Cell padding
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    # Table positioning

    table_width = PAGE_WIDTH
    table_height = 35

    table_x = 0
    table_y = 280

    col_widths = [220, 80, 70, 95, 80, 50]
    table = Table(
        data,
        colWidths=col_widths,
        rowHeights=table_height
    )
    table.setStyle(TableStyle([

        # Heading row - light grey
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#A29B9B")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

        # Product rows - white background
        ("BACKGROUND", (0, 1), (-1, -1), colors.white),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),

        # Text formatting
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

        # Alignment
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("ALIGN", (0, 1), (0, -1), "LEFT"),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),

        # Grey cell borders
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#877D7D")),

        # Cell padding
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),

    ]))

    table.wrapOn(pdf, PAGE_WIDTH, PAGE_HEIGHT)
    table.drawOn(pdf, table_x, table_y)
    # BANK DETAILS

    bank_x = 0
    bank_y = 250

    bank_width = 320

    bank_col_widths = [130, 190]
    bank_row_heights = [22, 22, 22, 22]

    bank_data = [
        ["A/C Name", "Abhishek Monarch Emmanual"],
        ["A/C No.", "43412581363"],
        ["IFSC Code", "SBIN0000466"],
        ["Branch", "Ratlam, Madhya Pradesh"]
    ]
    bank_table = Table(
        bank_data,
        colWidths=bank_col_widths,
        rowHeights=bank_row_heights
    )

    bank_table.setStyle(TableStyle([

        ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),

        ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),

        ("ALIGN", (0, 0), (0, -1), "LEFT"),
        ("ALIGN", (1, 0), (1, -1), "RIGHT"),

        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

        ("ROWBACKGROUNDS", (0, 0), (-1, -1),
        [colors.HexColor("#E6E6E6"), colors.white]),

        ("LINEBELOW", (0, 0), (-1, -1),
        0.6, colors.HexColor("#777777")),

        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),

    ]))

    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 11)

    pdf.drawString(bank_x, bank_y + 12, "Bank Details:")

    bank_table.wrapOn(pdf, PAGE_WIDTH, PAGE_HEIGHT)
    bank_table.drawOn(pdf, bank_x, bank_y - 88)

    # TERMS & CONDITIONS

    terms_x = 0
    terms_y = 120

    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 11)

    pdf.drawString(terms_x, terms_y, "Terms & Conditions")

    # Terms
    pdf.setFont("Helvetica", 9)

    pdf.drawString(terms_x, terms_y - 18,
                "1.  Payment : 100% Advance.")

    pdf.drawString(terms_x, terms_y - 32,
                "2.  Delivery Scope of Atal Adhesives.")

    pdf.drawString(terms_x, terms_y - 46,
                "3.  Subject to Ratlam Jurisdiction.")

    pdf.drawString(terms_x, terms_y - 60,
                "4.  Goods once sold will not be taken back.")

    pdf.drawString(terms_x, terms_y - 74,
                "5.  Our responsibility ceases as soon as goods leave our")

    pdf.drawString(terms_x + 16, terms_y - 87,
                "premises.")

    # Horizontal separator

    pdf.setStrokeColor(colors.black)
    pdf.setLineWidth(1.2)

    pdf.line(
        0, 15,
        PAGE_WIDTH, 15
    )
    # Footer

    footer_text = (
        "Atal Adhesives, M/S Abhishek Monarch Emmanual, "
        "Plot no. 13, Alcohol Plant, Ratlam - 457001, M.P."
    )

    pdf.setFillColor(colors.black)
    pdf.setFont("Helvetica-Bold", 5)

    pdf.drawCentredString(
        PAGE_WIDTH / 2,
        5,
        footer_text
    )

    pdf.setFont("Helvetica-Bold", 9)

    pdf.drawString(
        405,
        17,
        "Authorized Signatory of Atal Adhesives"
    )

    # Company Seal
    seal_width = 150
    seal_height = 100
    seal_x = 450
    seal_y = 27
    pdf.drawImage(
        str(SEAL_PATH),
        seal_x,
        seal_y,
        width=seal_width,
        height=seal_height,
        preserveAspectRatio=True,
        anchor="c",
        mask="auto"
    )

    # GST Calculation Summary

    gst_x = 340
    gst_y = 130

    gst_data = [
        ["Description", "Amount (Rs)"],
        ["Taxable Amount", f'{invoice_data["amount"]:,.2f}'],
        ["CGST", f'{invoice_data["cgst"]:,.2f}'],
        ["SGST", f'{invoice_data["sgst"]:,.2f}'],
        ["Round Off", f'{invoice_data["round_off"]:,.2f}'],
        ["AMOUNT PAYABLE", f'{invoice_data["amount_payable"]:,.2f}']
    ]
    gst_col_widths = [155, 100]
    gst_row_heights = [24, 22, 22, 22, 22, 28]

    gst_table = Table(
        gst_data,
        colWidths=gst_col_widths,
        rowHeights=gst_row_heights
    )

    gst_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D5C9C9")),
        ("BACKGROUND", (0, 1), (-1, -2), colors.white),
        ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#9EA08B")),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -2), "Helvetica"),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),

        ("FONTSIZE", (0, 0), (-1, -1), 11),
        ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),

        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("ALIGN", (1, 1), (1, -1), "RIGHT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#A6A6A6")),

        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))

    gst_table.wrapOn(pdf, PAGE_WIDTH, PAGE_HEIGHT)
    gst_table.drawOn(pdf, gst_x, gst_y)
    # Save PDF
    pdf.save()
    print(f"A4 white invoice page created {pdf_file_path} !!!")
    return pdf_file_path
    