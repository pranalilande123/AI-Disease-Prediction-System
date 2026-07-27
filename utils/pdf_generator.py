from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(patient_name, age, prediction, probability):
    filename = f"{patient_name}_Report.pdf"

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Disease Prediction Report</b>", styles["Title"]))
    story.append(Paragraph(f"Patient Name: {patient_name}", styles["Normal"]))
    story.append(Paragraph(f"Age: {age}", styles["Normal"]))
    story.append(Paragraph(f"Prediction: {prediction}", styles["Normal"]))
    story.append(Paragraph(f"Probability: {probability:.2f}%", styles["Normal"]))

    doc.build(story)

    return filename
