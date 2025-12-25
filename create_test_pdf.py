
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_hr_policy_pdf():
    c = canvas.Canvas("data/raw/hr_policy.pdf", pagesize=letter)
    
    content = [
        "HR POLICY DOCUMENT",
        "",
        "1. LEAVE POLICY",
        "New employees are entitled to 15 days paid leave after completing 6 months.",
        "Senior employees with 3+ years get 25 days paid leave.",
        "Sick leave is limited to 10 days per year with medical certificate.",
        "",
        "2. WORK FROM HOME POLICY", 
        "Employees can work from home up to 2 days per week.",
        "Manager approval is required for remote work.",
        "",
        "3. EXPENSE POLICY",
        "Travel expenses must be submitted within 30 days.",
        "Maximum hotel reimbursement is $200 per night.",
        "Meals are reimbursed up to $50 per day."
    ]
    
    y = 750
    for line in content:
        c.drawString(50, y, line)
        y -= 20
    
    c.save()
    print("Created: data/raw/hr_policy.pdf")

if __name__ == "__main__":
    create_hr_policy_pdf()