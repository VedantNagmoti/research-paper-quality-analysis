import fitz

def extract_text_from_pdf(pdf_file):
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def extract_sections(text):
    sections = {}
    current = "other"
    sections[current] = ""

    for line in text.split("\n"):
        l = line.lower().strip()
        if l in ["abstract","introduction","methodology","methods",
                 "results","discussion","conclusion","references"]:
            current = l
            sections[current] = ""
        else:
            sections[current] += line + " "
    return sections
