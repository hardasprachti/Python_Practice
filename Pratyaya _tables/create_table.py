from fpdf import FPDF

class MultiColumnPDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Multiplication Tables (1-99)', 0, 1, 'C')
        self.ln(5)

def generate_grid_pdf(filename):
    pdf = MultiColumnPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Grid Config
    num_cols = 4
    col_width = (pdf.w - 20) / num_cols
    table_height = 65  # Adjust based on font size/spacing
    
    # Initial positions
    start_y = pdf.get_y()
    
    for num in range(9, 100):
        # Determine column (0, 1, 2, or 3) and current row block
        col_idx = (num - 1) % num_cols
        
        # If we start a new row of tables, check if there's enough vertical space
        if col_idx == 0 and num > 1:
            if pdf.get_y() + table_height > 270: # Page boundary check
                pdf.add_page()
                start_y = pdf.get_y()
            else:
                start_y += table_height
        
        # Calculate X position for current table
        current_x = 10 + (col_idx * col_width)
        pdf.set_xy(current_x, start_y)
        
        # Draw Table Title
        pdf.set_font("Arial", 'B', 18)
        pdf.cell(col_width, 6, f"Table of {num}", ln=1)
        
        # Draw Table Rows
        pdf.set_font("Arial", size=15)
        for i in range(1, 11):
            pdf.set_x(current_x)
            pdf.cell(col_width, 5, f"{num} x {i} = {num * i}", ln=1)
            
    pdf.output(filename)
    print(f"Optimized PDF saved as {filename}")

if __name__ == "__main__":
    generate_grid_pdf("Multiplication_Tables_Grid.pdf")
