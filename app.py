import streamlit as st 
import pandas as pd
from database import save_invoice , get_invoices
from templates import create_pdf
from pathlib import Path


# TABLE CREATION PRODUCT 
product_data = pd.DataFrame([
    ["BLOCKFIX PRO - 40 KGS", "3214", 0, 0.0, 0.0, 18.0],
    ["Floor Grip Tile Adhesive - 20 KGS (Type 1)", "3214", 0, 0.0, 0.0, 18.0],
    ["Wallflex Tile Adhesives - 20 KGS (Type 2)", "3214", 0, 0.0, 0.0, 18.0],
    ["Stonelock Pro Tile Adhesive - 20 KGS (Type 3)", "3214", 0, 0.0, 0.0, 18.0]
], columns=[
    "Item",
    "HSN/SAC Code",
    "Qty. (Bags)",
    "Price / Unit (₹)",
    "Amount (₹)",
    "GST Rate (%)"
])




# Company Header
logo_col, details_col = st.columns([4,4])

with logo_col:
    st.image("assets/LOGONEW.png", width=220)

with details_col:
    st.markdown(
        """
        <div style="line-height:1.35;">
            <h2 style="margin:0; padding:0; font-size:46px;">
                ATAL ADHESIVES
            </h2>
            <div style="font-size:30px; font-weight:600;">
                M/S Abhishek Monarch Emmanual
            </div>
            <div style="font-size:15px;">
                Plot No. 13, Industrial Park, Alcohol Plant, Ratlam – 457001, M.P.
            </div>
            <div style="font-size:15px;">
                <b>GSTIN:</b> 23ABZPE9669H1ZX &nbsp; | &nbsp;
                <b>PAN:</b> ABZPE9669H &nbsp; | &nbsp;
                <b>UDYAM:</b> UDYAM-MP-37-0019893
            </div>
            <div style="font-size:15px;">
                <b>Sales:</b> +91-95893-72312 &nbsp; | &nbsp;
                <b>Manufacturing:</b> +91-98932-23203
            </div>
            <div style="font-size:15px;">
                sales@ataladhesives.com &nbsp; | &nbsp; www.ataladhesives.com
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

col1, col2 = st.columns(2)

with col1:

    with st.container(border=True):
        st.subheader("Invoice Details")

        invoice_number = st.text_input(
            "Invoice Number", value="INV-000061"
        )

        billing_date = st.date_input(
            "Billing Date", format="DD-MM-YYYY"
        )

    with st.container(border=True):
        st.subheader("Shipped To")

        freight_line_1 = st.text_input("Freight Details - Line 1",value="FRIEGHT VIA ROAD TO [CLIENT_NAME]")
        freight_line_2 = st.text_input("Freight Details - Line 2", value="[COMAPNAY NAME]")
        shipping_recipient = st.text_input("Recipient Name")
        shipping_address = st.text_input("Shipping Address", value = "[STREET,CITY,PINCODE]")
        shipping_poc = st.text_input("POC Name")
        shipping_phone = st.text_input("POC Phone Number")


with col2:

    with st.container(border=True):
        st.subheader("Billed To")

        customer_name = st.text_input("Customer Name")
        company_name = st.text_input("Company Name")
        customer_address_1 = st.text_input("Address - Line 1")
        customer_address_2 = st.text_input("Address - Line 2")
        customer_phone = st.text_input("Phone Number")
        customer_gstin = st.text_input("GST Number")
        
        
 ### TABLE       
product_data = pd.DataFrame([
    ["BLOCKFIX PRO - 40 KGS", "3214", 0, 0.0, 18.0],
    ["Floor Grip Tile Adhesive - 20 KGS (Type 1)", "3214", 0, 0.0, 18.0],
    ["Wallflex Tile Adhesives - 20 KGS (Type 2)", "3214", 0, 0.0, 18.0],
    ["Stonelock Pro Tile Adhesive - 20 KGS (Type 3)", "3214", 0, 0.0, 18.0]
], columns=[
    "Item",
    "HSN/SAC Code",
    "Qty. (Bags)",
    "Price / Unit (₹)",
    "GST Rate (%)"
])

edited_products = st.data_editor(
    product_data,
    num_rows="dynamic",
    width="stretch",
    key="product_editor",
    column_config={
        "Item": st.column_config.TextColumn("Item"),
        "HSN/SAC Code": st.column_config.TextColumn("HSN/SAC Code"),
        "Qty. (Bags)": st.column_config.NumberColumn("Qty. (Bags)", min_value=0),
        "Price / Unit (₹)": st.column_config.NumberColumn("Price / Unit (₹)", min_value=0),
        "GST Rate (%)": st.column_config.NumberColumn("GST Rate (%)", min_value=0)
    }
)
st.subheader("Product Prices Including GST")

for start in range(0, len(edited_products), 2):
    cols = st.columns(2)

    for col, (_, row) in zip(
        cols,
        edited_products.iloc[start:start + 2].iterrows()
    ):
        price = row["Price / Unit (₹)"]
        qty = row["Qty. (Bags)"]
        gst = row["GST Rate (%)"]

        price_gst = price * (1 + gst / 100)

        with col:
            with st.container(border=True):
                st.markdown(f"**{row['Item']}**")
                st.metric("Price incl. GST", f"₹{price_gst:,.2f}")
                st.caption(f"Qty: {qty:g}  |  Total: ₹{qty * price_gst:,.2f}")
# Calculate total amount
total_amount = (
    edited_products["Qty. (Bags)"] *
    edited_products["Price / Unit (₹)"]
).sum()

st.metric("Total Amount", f"₹ {total_amount:,.2f}")


# GST Calculations
cgst = total_amount * 0.09
sgst = total_amount * 0.09

# Final amount
amount_payable = total_amount + cgst + sgst
# GST Calculations
cgst = total_amount * 0.09
sgst = total_amount * 0.09

# Amount before rounding
total_before_roundoff = total_amount + cgst + sgst

# Round off to nearest rupee
amount_payable = round(total_before_roundoff)

# Calculate round off difference
round_off = amount_payable - total_before_roundoff

st.subheader("Calculation Summary")

with st.container(border=True):

    col1, col2 = st.columns(2)

    col1.metric("Amount", f"₹ {total_amount:,.2f}")
    col2.metric("CGST @ 9%", f"₹ {cgst:,.2f}")

    col3, col4 = st.columns(2)

    col3.metric("SGST @ 9%", f"₹ {sgst:,.2f}")
    col4.metric("Round Off", f"₹ {round_off:,.2f}")

    st.divider()

    st.metric(
        "AMOUNT PAYABLE",
        f"₹ {amount_payable:,.2f}"
    )

with st.container(border=True):
    st.subheader("Terms & Conditions")

    terms = [
        "Payment: 100% Advance.",
        "Delivery Scope of Atal Adhesives.",
        "Subject to Ratlam Jurisdiction.",
        "Goods once sold will not be taken back.",
        "Our responsibility ceases as soon as goods leave our premises."
    ]

    for i in range(len(terms)):
        terms[i] = st.text_input(
            f"Term {i + 1}",
            value=terms[i],
            key=f"term_{i}"
        )

    show_seal = st.checkbox(
        "AUTHORIZED SIGNATORY",
        value=True
    )
    
# Company Seal
seal_width = 200
seal_height = 95

seal_x = 450
seal_y = 17
if show_seal:
    st.image(
        "assets/bitmap.png",
        
        width=seal_width,
        
    )

st.markdown("""
<style>
@media print {
    header, footer, [data-testid="stToolbar"] {
        display: none !important;
    }

    @page {
        size: A4;
        margin: 10mm;
    }
}
</style>
""", unsafe_allow_html=True)

invoice_data = {
    "invoice_number": invoice_number,
    "billing_date": str(billing_date),

    "customer_name": customer_name,
    "company_name": company_name,
    "customer_address_1": customer_address_1,
    "customer_address_2": customer_address_2,
    "customer_phone": customer_phone,
    "customer_gstin": customer_gstin,

    "freight_line_1": freight_line_1,
    "freight_line_2": freight_line_2,
    "shipping_recipient": shipping_recipient,
    "shipping_address": shipping_address,
    "shipping_poc": shipping_poc,
    "shipping_phone": shipping_phone,

    "products": edited_products.to_dict(orient="records"),

    "amount": float(total_amount),
    "cgst": float(cgst),
    "sgst": float(sgst),
    "round_off": float(round_off),
    "amount_payable": float(amount_payable)
}

st.divider()

# STEP 1: SAVE INVOICE AS JSON
if st.button("Save Invoice", type="primary"):

    saved_path = save_invoice(invoice_data)

    st.session_state["saved_invoice_path"] = str(saved_path)

    # Clear previous PDF session path
    st.session_state.pop("generated_pdf_path", None)

    st.success("Invoice saved successfully!")
    st.write("JSON File:", saved_path)


# STEP 2: SHOW PDF ACTIONS AFTER JSON IS SAVED
if "saved_invoice_path" in st.session_state:

    col1, col2 = st.columns(2)

    # OPTION 1: CREATE PDF ON LAPTOP
    with col1:

        if st.button("Create PDF"):

            pdf_path = create_pdf(
                st.session_state["saved_invoice_path"]
            )

            st.session_state["generated_pdf_path"] = str(pdf_path)

            st.success("PDF saved in output folder!")
            st.write("PDF File:", pdf_path)


    # OPTION 2: GENERATE AND DOWNLOAD PDF
    with col2:

        if st.button("Download PDF"):

            pdf_path = create_pdf(
                st.session_state["saved_invoice_path"]
            )

            st.session_state["generated_pdf_path"] = str(pdf_path)

            st.session_state["download_pdf_ready"] = True


# STEP 3: DISPLAY DOWNLOAD BUTTON
if st.session_state.get("download_pdf_ready", False):

    pdf_path = st.session_state["generated_pdf_path"]

    with open(pdf_path, "rb") as pdf_file:

        st.download_button(
            label="Confirm Download PDF",
            data=pdf_file,
            file_name=Path(pdf_path).name,
            mime="application/pdf"
        )