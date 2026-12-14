import json
import os
from datetime import datetime

DATABASE_PATH = "data/invoices"

import json
import os
import re
from datetime import datetime

INVOICE_FOLDER = "data/invoices"


def create_filename(invoice_data):

    invoice_number = invoice_data["invoice_number"]
    company_name = invoice_data["company_name"]

    # Clean company name for filename
    company_name = re.sub(
        r"[^A-Za-z0-9]+", "-", company_name
    ).strip("-").upper()

    # Generate timestamp and date
    now = datetime.now()
    timestamp = now.strftime("%H%M%S")
    datestamp = now.strftime("%Y%m%d")

    filename = (
        f"{invoice_number}_{company_name}_"
        f"{timestamp}_{datestamp}.json"
    )

    return filename


def save_invoice(invoice_data):

    os.makedirs(INVOICE_FOLDER, exist_ok=True)

    filename = create_filename(invoice_data)
    file_path = os.path.join(INVOICE_FOLDER, filename)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(invoice_data, file, indent=4, ensure_ascii=False)

    return file_path


def get_invoices():

    os.makedirs(INVOICE_FOLDER, exist_ok=True)

    invoices = []

    for filename in os.listdir(INVOICE_FOLDER):

        if filename.endswith(".json"):

            file_path = os.path.join(INVOICE_FOLDER, filename)

            with open(file_path, "r", encoding="utf-8") as file:
                invoice_data = json.load(file)

            invoices.append(invoice_data)

    return invoices
def create_filename_pdf(invoice_data):

    invoice_number = invoice_data["invoice_number"]
    company_name = invoice_data["company_name"]

    # Clean company name for filename
    company_name = re.sub(
        r"[^A-Za-z0-9]+", "-", company_name
    ).strip("-").upper()

    # Generate timestamp and date
    now = datetime.now()
    timestamp = now.strftime("%H%M%S")
    datestamp = now.strftime("%Y%m%d")

    filename = (
        f"{invoice_number}_{company_name}_"
        f"{timestamp}_{datestamp}.pdf"
    )

    return filename