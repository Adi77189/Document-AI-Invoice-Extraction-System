# ui/app.py

import streamlit as st
import os
import json
import subprocess

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPLOAD_DIR = os.path.join(PROJECT_ROOT, "ui_uploads")
OUTPUT_JSON = os.path.join(PROJECT_ROOT, "sample_output", "result.json")

st.set_page_config(page_title="Document AI Invoice Extractor", layout="centered")

st.title("📄 Document AI – Invoice Extraction Demo")

uploaded_file = st.file_uploader(
    "Upload Invoice (Image or PDF)",
    type=["png", "jpg", "jpeg", "pdf"]
)


if uploaded_file:
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("File uploaded successfully.")

    if st.button("Run Extraction"):
        with st.spinner("Running extraction pipeline..."):

            if os.path.exists(OUTPUT_JSON):
                os.remove(OUTPUT_JSON)

            result = subprocess.run(
                ["python", "src/executable.py", file_path],
                cwd=PROJECT_ROOT,
                capture_output=True,
                text=True
            )

        if result.returncode != 0:
            st.error("Pipeline crashed")
            st.code(result.stderr)
        else:
            st.success("Extraction completed successfully")

            with open(OUTPUT_JSON, "r", encoding="utf-8") as f:
                data = json.load(f)

            result = data[0]
            fields = result["fields"]

            st.subheader("📌 Extracted Fields")

            table = []
            for k, v in {
                "Dealer Name": fields["dealer_name"],
                "Model Name": fields["model_name"],
                "Horse Power": fields["horse_power"],
                "Asset Cost": fields["asset_cost"],
                "Stamp Present": fields["stamp"]["present"],
                "Signature Present": fields["signature"]["present"],
            }.items():
                table.append({
                    "Field": k,
                    "Value": v if v is not None else "Not detected"
                })

            st.table(table)

            st.subheader("📊 Confidence Score")
            st.metric("Document Confidence", result["confidence"])
            st.caption(f"Processed file: {result['doc_id']}")

    try:
        os.remove(file_path)
    except:
        pass
