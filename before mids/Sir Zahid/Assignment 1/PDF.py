from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

input_file = "Scaling.py"
output_file = "Assignment1.pdf"

c = canvas.Canvas(output_file, pagesize=letter)
width, height = letter

with open(input_file, "r") as f:
    lines = f.readlines()

y = height - 40
for line in lines:
    if y < 40:
        c.showPage()
        y = height - 40
    c.drawString(40, y, line.strip())
    y -= 12

c.save()

print("PDF created successfully!")
