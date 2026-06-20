from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet
import os

# Create PDF
doc = SimpleDocTemplate("Cancer_Project_Report.pdf")

styles = getSampleStyleSheet()

elements = []

# -------------------------
# Title Page
# -------------------------

elements.append(
    Paragraph(
        "Multi Cancer Classification using Deep Learning",
        styles['Title']
    )
)

elements.append(Spacer(1,20))

elements.append(
    Paragraph(
        "Project Report",
        styles['Heading2']
    )
)

elements.append(PageBreak())

# -------------------------
# Project Description
# -------------------------

elements.append(
    Paragraph(
        "Dataset: Multi Cancer Dataset (130,000 Images, 8 Cancer Types)",
        styles['Heading1']
    )
)

elements.append(
    Paragraph(
        """
        This project develops a Deep Learning model capable of
        classifying cancer images into 8 different cancer categories.

        Classes:

        • ALL
        • Brain Cancer
        • Breast Cancer
        • Cervical Cancer
        • Kidney Cancer
        • Lung and Colon Cancer
        • Lymphoma
        • Oral Cancer
        """,
        styles['BodyText']
    )
)

elements.append(PageBreak())

# -------------------------
# Add Images
# -------------------------

images = [
    "Model Accuracy.png",
    "Model Loss.png",
    "confusion_matrix.png",
    "dataset_distribution.png",
    "dataset_pie_chart.png",
    "sample_images_grid.png"
]

for img in images:

    if os.path.exists(img):

        elements.append(
            Paragraph(
                img,
                styles['Heading2']
            )
        )

        elements.append(
            Image(
                img,
                width=450,
                height=300
            )
        )

        elements.append(Spacer(1,20))

# -------------------------
# Classification Report
# -------------------------

if os.path.exists("classification_report.txt"):

    elements.append(PageBreak())

    elements.append(
        Paragraph(
            "Classification Report",
            styles['Heading1']
        )
    )

    with open(
        "classification_report.txt",
        "r",
        encoding="utf-8"
    ) as f:

        report_text = f.read()

    elements.append(
        Paragraph(
            f"<pre>{report_text}</pre>",
            styles['Code']
        )
    )

# -------------------------
# Build PDF
# -------------------------

doc.build(elements)

print("PDF Created Successfully")
print("Saved as Cancer_Project_Report.pdf")