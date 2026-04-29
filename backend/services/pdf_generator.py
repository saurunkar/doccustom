import fitz  # PyMuPDF
from pathlib import Path

class PDFGenerator:
    def __init__(self):
        pass
    
    def generate_custom_pdf(self, template_path, fields_data, output_path):
        """
        Generate a new PDF by overlaying custom text on template
        
        Args:
            template_path: Path to original PDF template
            fields_data: List of field objects with position and new values
            output_path: Where to save the generated PDF
        """
        doc = fitz.open(template_path)
        
        try:
            for field in fields_data:
                page_num = field["position"]["page"]
                bbox = field["position"]["bbox"]
                new_value = field["value"]
                
                page = doc[page_num]
                
                # Create a white rectangle to cover old text
                rect = fitz.Rect(bbox)
                page.draw_rect(rect, color=(1, 1, 1), fill=(1, 1, 1))
                
                # Insert new text
                font_size = field["position"].get("size", 12)
                font_name = "helv"  # Helvetica - widely supported
                
                # Calculate text position (adjust for alignment)
                text_rect = fitz.Rect(bbox)
                
                page.insert_textbox(
                    text_rect,
                    new_value,
                    fontsize=font_size,
                    fontname=font_name,
                    color=self._normalize_color(field["position"].get("color", 0)),
                    align=fitz.TEXT_ALIGN_LEFT
                )
            
            # Save the modified PDF
            doc.save(output_path)
            
        finally:
            doc.close()
        
        return output_path
    
    def _normalize_color(self, color_value):
        """Convert color value to RGB tuple"""
        if isinstance(color_value, int):
            # Convert integer color to RGB
            r = ((color_value >> 16) & 0xFF) / 255.0
            g = ((color_value >> 8) & 0xFF) / 255.0
            b = (color_value & 0xFF) / 255.0
            return (r, g, b)
        return (0, 0, 0)  # Default to black
    
    def generate_preview(self, template_path, fields_data, output_path, page_num=0):
        """
        Generate a preview image of the first page with custom text
        """
        # First generate the PDF
        temp_pdf = output_path.parent / f"temp_{output_path.name}"
        self.generate_custom_pdf(template_path, fields_data, temp_pdf)
        
        # Then convert to image
        doc = fitz.open(temp_pdf)
        page = doc[page_num]
        
        # Render at 2x resolution for better quality
        mat = fitz.Matrix(2, 2)
        pix = page.get_pixmap(matrix=mat)
        
        # Save as PNG
        img_path = output_path.parent / f"{output_path.stem}.png"
        pix.save(str(img_path))
        
        doc.close()
        
        # Clean up temp PDF
        temp_pdf.unlink()
        
        return img_path
