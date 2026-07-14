import time
import asyncio
from app.models.invoice import Invoice

def generate_pdf_and_email_invoice(invoice_id: int, tenant_id: int, amount: float):
    print(f"\n[BACKGROUND TASK STARTED] Generating PDF for Invoice #{invoice_id}...")
    
    # Simulate heavy processing (e.g., generating PDF, connecting to SMTP server)
    time.sleep(3)
    
    print(f"[BACKGROUND TASK UPDATE] PDF Generated successfully.")
    print(f"[BACKGROUND TASK UPDATE] Sending email to customer with amount ${amount:.2f}...")
    
    time.sleep(2)
    
    print(f"[BACKGROUND TASK COMPLETED] Email sent successfully for Invoice #{invoice_id}!\n")
