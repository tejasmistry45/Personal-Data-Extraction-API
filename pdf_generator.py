from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import os

def generate_personal_data_pdf(output_filename="personal_data.pdf"):
    """
    Generate a PDF with personal information
    """
    # Create the PDF
    c = canvas.Canvas(output_filename, pagesize=letter)
    width, height = letter
    
    # Add title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Personal Information Document")
    
    # Add personal details
    c.setFont("Helvetica", 12)
    y_position = height - 100
    
    personal_info = {
        "Full Name": "TejasH Mukeshbhai MistrY",
        "Email Address": "mistrytejasm@email.com", 
        "Mobile Number": "+91-97140896054",
        "Aadhaar Card Number": "1234-5678-9012",
        "Address": "123, MG Road, Sector 15, Bangalore, Karnataka - 560001",
        "Date of Birth": "15-08-1995",
        "Occupation": "AI/ML Engineer"
    }
    
    for key, value in personal_info.items():
        c.drawString(50, y_position, f"{key}: {value}")
        y_position -= 25
    
    # Add some additional text to make it more realistic
    c.drawString(50, y_position - 20, "This document contains sensitive personal information.")
    c.drawString(50, y_position - 40, "Please handle with care and maintain confidentiality.")
    
    c.save()
    print(f"PDF generated: {output_filename}")

if __name__ == "__main__":
    generate_personal_data_pdf()
