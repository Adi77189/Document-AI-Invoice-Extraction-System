# src/utils/pdf_utils.py

import os
from pdf2image import convert_from_path


def pdf_to_images(pdf_path, output_dir):
    """
    Converts PDF to images (one image per page)
    Returns list of image paths
    """
    os.makedirs(output_dir, exist_ok=True)

    pages = convert_from_path(
        pdf_path,
        dpi=300
    )

    image_paths = []

    for i, page in enumerate(pages):
        img_path = os.path.join(output_dir, f"page_{i+1}.png")
        page.save(img_path, "PNG")
        image_paths.append(img_path)

    return image_paths
