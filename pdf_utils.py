import os
from datetime import datetime
from fpdf import FPDF


def save_report_as_pdf(agent_name: str, content: str, output_dir: str = "reports") -> str:
    """Saves an agent's output as a clean PDF and returns the file path."""
    os.makedirs(output_dir, exist_ok=True)

    safe_name = agent_name.lower().replace(" ", "_").replace("/", "_").replace("&", "and")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(output_dir, f"{safe_name}_{timestamp}.pdf")

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Header
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, f"Agent Report: {agent_name}", ln=True)

    pdf.set_font("Helvetica", "I", 10)
    pdf.cell(0, 8, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
    pdf.ln(5)

    # Body text (sanitize unsupported unicode characters for built-in Helvetica font)
    pdf.set_font("Helvetica", "", 11)
    clean_text = content.encode("latin-1", "replace").decode("latin-1")
    pdf.multi_cell(0, 7, clean_text)

    pdf.output(file_path)
    return file_path
