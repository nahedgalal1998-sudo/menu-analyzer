

import streamlit as st
import pdfplumber
import pandas as pd
import pytesseract
from PIL import Image
import re

st.title("Menu Analyzer Tool")

uploaded_file = st.file_uploader(
    "Upload menu (PDF, Excel, JPG)", 
    type=["pdf","xlsx","xls","jpg","jpeg","png"]
)

text = ""

if uploaded_file:

    file_type = uploaded_file.name.split(".")[-1]

    if file_type == "pdf":
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

    elif file_type in ["xlsx","xls"]:
        df = pd.read_excel(uploaded_file)
        text = df.astype(str).to_string()

    elif file_type in ["jpg","jpeg","png"]:
        image = Image.open(uploaded_file)
        text = pytesseract.image_to_string(image)

    lines = text.split("\n")

    items = 0
    descriptions = 0
    choices = 0
    sizes = 0
    addons = 0

    for line in lines:

        if re.search(r"\d+", line):
            items += 1

        if len(line.split()) > 6:
            descriptions += 1

        if any(word in line.lower() for word in ["choice","choose","option"]):
            choices += 1

        if any(word in line.lower() for word in ["small","medium","large","size"]):
            sizes += 1

        if any(word in line.lower() for word in ["extra","add","addon","+"]):
            addons += 1

    st.subheader("Results")

    st.write("Items:", items)
    st.write("Descriptions:", descriptions)
    st.write("Choices:", choices)
    st.write("Sizes:", sizes)
    st.write("Add-ons:", addons)