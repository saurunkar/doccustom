import fitz  # PyMuPDF
import json

class PDFAnalyzer:
    def __init__(self):
        pass
    
    def extract_text_with_positions(self, pdf_path):
        """
        Extract all text from PDF with their coordinates
        Returns: List of text blocks with position data
        """
        doc = fitz.open(pdf_path)
        text_data = []
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            blocks = page.get_text("dict")["blocks"]
            
            for block in blocks:
                if "lines" in block:  # Text block
                    for line in block["lines"]:
                        for span in line["spans"]:
                            text_data.append({
                                "page": page_num,
                                "text": span["text"],
                                "bbox": span["bbox"],  # (x0, y0, x1, y1)
                                "font": span["font"],
                                "size": span["size"],
                                "color": span["color"]
                            })
        
        doc.close()
        return text_data
    
    def get_pdf_info(self, pdf_path):
        """Get basic PDF information"""
        doc = fitz.open(pdf_path)
        info = {
            "page_count": len(doc),
            "pages": []
        }
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            info["pages"].append({
                "number": page_num,
                "width": page.rect.width,
                "height": page.rect.height
            })
        
        doc.close()
        return info
    
    def render_page_image(self, pdf_path, page_num=0, zoom=2.0):
        """Render PDF page as image for preview"""
        doc = fitz.open(pdf_path)
        page = doc[page_num]
        
        # Render page to pixmap
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat)
        
        # Convert to PNG bytes
        img_data = pix.tobytes("png")
        
        doc.close()
        return img_data
