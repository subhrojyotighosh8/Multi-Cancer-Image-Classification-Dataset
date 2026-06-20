import os
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Image,
    Preformatted
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

# ====================================================
# PROJECT FOLDER
# ====================================================

PROJECT_DIR = r"C:\Users\subhr\Downloads\Cancer Project"

OUTPUT_PDF = os.path.join(
    PROJECT_DIR,
    "Complete_Project_Report.pdf"
)

# ====================================================

styles = getSampleStyleSheet()

doc = SimpleDocTemplate(OUTPUT_PDF)

elements = []

# Title
elements.append(
    Paragraph(
        "Cancer Classification Project Report",
        styles["Title"]
    )
)

elements.append(Spacer(1, 20))

# Get files
all_files = os.listdir(PROJECT_DIR)

py_files = sorted(
    [f for f in all_files if f.endswith(".py")]
)

image_files = sorted(
    [
        f for f in all_files
        if f.lower().endswith(
            (".png", ".jpg", ".jpeg")
        )
    ]
)

# ====================================================
# SOURCE CODE SECTION
# ====================================================

elements.append(
    Paragraph(
        "Python Source Files",
        styles["Heading1"]
    )
)

for py_file in py_files:

    path = os.path.join(PROJECT_DIR, py_file)

    elements.append(
        Paragraph(py_file, styles["Heading2"])
    )

    try:
        with open(path, "r", encoding="utf-8") as f:
            code = f.read()
    except Exception as e:
        code = f"Error reading file: {e}"

    elements.append(
        Preformatted(code, styles["Code"])
    )

    elements.append(Spacer(1, 12))
    elements.append(PageBreak())

# ====================================================
# FIGURES SECTION
# ====================================================

elements.append(
    Paragraph(
        "Generated Figures",
        styles["Heading1"]
    )
)

elements.append(Spacer(1, 12))

for img in image_files:

    img_path = os.path.join(PROJECT_DIR, img)

    elements.append(
        Paragraph(img, styles["Heading2"])
    )

    try:
        elements.append(
            Image(
                img_path,
                width=5.5 * inch,
                height=4 * inch
            )
        )

    except Exception as e:
        elements.append(
            Paragraph(
                f"Unable to load image: {e}",
                styles["Normal"]
            )
        )

    elements.append(Spacer(1, 15))

doc.build(elements)

print("\nPDF CREATED SUCCESSFULLY")
print(OUTPUT_PDF)