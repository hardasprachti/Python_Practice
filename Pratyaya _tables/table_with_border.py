from fpdf import FPDF

class DynamicGridPDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Multiplication Tables', 0, 1, 'C')
        self.ln(5)

def generate_bordered_pdf(numbers_to_print, filename):
    pdf = DynamicGridPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Grid Config
    num_cols = 4
    col_width = (pdf.w - 20) / num_cols
    table_height = 68  # Height of the table box
    padding = 2       # Internal padding from border
    
    # Initial vertical position
    start_y = pdf.get_y()
    
    # enumerate(numbers_to_print) ensures we always start at column 0 (index 0)
    for idx, num in enumerate(numbers_to_print):
        col_idx = idx % num_cols
        
        # Move to a new row if we've filled the columns
        if col_idx == 0 and idx > 0:
            if pdf.get_y() + table_height > 270: # Standard A4 check
                pdf.add_page()
                start_y = pdf.get_y()
            else:
                start_y += table_height + 5 # 5 is vertical gap between rows
        
        current_x = 10 + (col_idx * col_width)
        
        # 1. DRAW BORDER: Uses rect() for a clean look
        pdf.set_draw_color(100, 100, 100) # Subtle gray
        pdf.set_line_width(0.5)
        pdf.rect(current_x, start_y, col_width - 2, table_height) # -2 for horizontal gap
        
        # 2. ADD TABLE CONTENT
        # Set cursor to top-left of the current table box
        pdf.set_xy(current_x + padding, start_y + padding)
        
        # Table Header
        pdf.set_font("Arial", 'B', 15)
        pdf.cell(col_width - (padding*2), 6, f"Table of {num}", ln=1, align='C')
        
        # Multiplication Rows
        pdf.set_font("Arial", size=13)
        for i in range(1, 11):
            pdf.set_x(current_x + padding)
            pdf.cell(col_width - (padding*2), 5, f"{num} x {i} = {num * i}", ln=1)
            
    pdf.output(filename)
    print(f"Dynamic PDF saved as {filename}")

if __name__ == "__main__":
    # EXAMPLE 1: Range 11 to 50
    # generate_bordered_pdf(range(11, 51), "Tables_11_to_50.pdf")
    
    # EXAMPLE 2: Specific range 60 to 70
    generate_bordered_pdf(range(11, 100), "Tables_11_to_99.pdf")
