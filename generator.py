from pathlib import Path
from docxtpl import DocxTemplate

from act_data import get_act_context



def generate_act_docx(act_number: str,) -> Path:
    TEMPLATE_PATH = Path("templates/act_template.docx")
    OUTPUT_DIR = Path("output")
    if not TEMPLATE_PATH.exists():
        raise FileNotFoundError(f"Шаблон не знайдено: {TEMPLATE_PATH}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    context = get_act_context(act_number)

    doc = DocxTemplate(TEMPLATE_PATH)
    doc.render(context)

    output_path = OUTPUT_DIR / f"act_{context['number']}.docx"
    doc.save(output_path)
    return output_path

if __name__ == "__main__":
    result_path = generate_act_docx("1")
    print(f"Документ сформовано: {result_path}")