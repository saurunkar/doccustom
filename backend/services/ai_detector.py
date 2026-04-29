import anthropic
import json

class AIDetector:
    def __init__(self, api_key):
        self.client = anthropic.Anthropic(api_key=api_key)
    
    def detect_editable_fields(self, text_data, pdf_info):
        """
        Use Claude to analyze extracted text and identify editable fields
        """
        # Prepare text summary for Claude
        text_summary = self._prepare_text_summary(text_data)
        
        prompt = f"""You are analyzing a certificate/document template to identify editable fields.

Here is all the text extracted from the PDF:
{text_summary}

Your task:
1. Identify which text pieces are likely meant to be customized (e.g., names, dates, designations, IDs)
2. Categorize each field (name, title, date, id, organization, etc.)
3. Provide a descriptive label for each field

Return ONLY a JSON array with this structure:
[
  {{
    "field_id": "field_1",
    "label": "Recipient Name",
    "original_text": "John Doe",
    "field_type": "text",
    "category": "name"
  }},
  ...
]

Rules:
- Only include fields that should be customizable
- Ignore static text like "Certificate of Achievement", "This certifies that", etc.
- Be smart about detecting placeholder patterns
- Return valid JSON only, no markdown or explanation"""

        try:
            message = self.client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            response_text = message.content[0].text.strip()
            
            # Remove markdown code blocks if present
            if response_text.startswith("```json"):
                response_text = response_text.split("```json")[1]
            if response_text.endswith("```"):
                response_text = response_text.rsplit("```", 1)[0]
            
            detected_fields = json.loads(response_text.strip())
            
            # Match detected fields with original position data
            return self._match_fields_with_positions(detected_fields, text_data)
            
        except Exception as e:
            print(f"AI Detection error: {e}")
            # Fallback: return basic detection
            return self._fallback_detection(text_data)
    
    def _prepare_text_summary(self, text_data):
        """Prepare readable text summary for Claude"""
        texts = []
        for idx, item in enumerate(text_data):
            texts.append(f"[{idx}] {item['text']}")
        return "\n".join(texts[:100])  # Limit to first 100 items
    
    def _match_fields_with_positions(self, detected_fields, text_data):
        """Match AI-detected fields with position data"""
        result = []
        
        for field in detected_fields:
            original_text = field.get("original_text", "")
            
            # Find matching text in position data
            for item in text_data:
                if original_text.lower() in item["text"].lower() or item["text"].lower() in original_text.lower():
                    result.append({
                        "id": field["field_id"],
                        "label": field["label"],
                        "value": item["text"],
                        "type": field.get("field_type", "text"),
                        "category": field.get("category", "other"),
                        "position": {
                            "page": item["page"],
                            "bbox": item["bbox"],
                            "font": item["font"],
                            "size": item["size"],
                            "color": item["color"]
                        }
                    })
                    break
        
        return result
    
    def _fallback_detection(self, text_data):
        """Simple fallback if AI detection fails"""
        # Look for common patterns
        result = []
        field_counter = 1
        
        keywords = ["name", "date", "id", "number", "designation", "title"]
        
        for item in text_data:
            text_lower = item["text"].lower()
            
            # Skip very short or very long text
            if len(item["text"]) < 2 or len(item["text"]) > 50:
                continue
            
            # Check if it matches common patterns
            if any(kw in text_lower for kw in keywords):
                result.append({
                    "id": f"field_{field_counter}",
                    "label": item["text"],
                    "value": item["text"],
                    "type": "text",
                    "category": "auto_detected",
                    "position": {
                        "page": item["page"],
                        "bbox": item["bbox"],
                        "font": item["font"],
                        "size": item["size"],
                        "color": item["color"]
                    }
                })
                field_counter += 1
        
        return result
