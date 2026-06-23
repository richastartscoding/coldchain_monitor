from fpdf import FPDF
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from models import Trip
from datetime import datetime

engine = create_engine("sqlite:///coldchain.db")

def generate_report():
    pdf = FPDF()
    pdf.add_page()

# Title
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(
    0,
    10,
    "Cold Chain Trip Report",
    new_x="LMARGIN",
    new_y="NEXT",
    align="C"
)

    pdf.ln(10)

# Table headers
    pdf.set_font("Helvetica", "B", 12)

    pdf.cell(30, 10, "Trip ID", border=1)
    pdf.cell(80, 10, "Route", border=1)
    pdf.cell(40, 10, "Status", border=1)
    pdf.ln()

# Fetch trip data from database
    with Session(engine) as session:
        trips = session.query(Trip).all()

    pdf.set_font("Helvetica", size=11)

    for trip in trips:
        pdf.cell(30, 10, str(trip.id), border=1)
        pdf.cell(80, 10, trip.route_name, border=1)
        pdf.cell(40, 10, trip.status, border=1)
        pdf.ln()

# Save PDF
    filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    pdf.output(filename)

    print(f"Report saved: {filename}")


generate_report()
