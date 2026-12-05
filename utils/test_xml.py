import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

template_path = Path("../templates/act_template.docx")

with zipfile.ZipFile(template_path) as zf:
    for name in zf.namelist():
        if name.endswith(".xml"):
            content = zf.read(name).decode("utf-8", errors="ignore")
            if "endfor" in content or "for " in content:
                root = ET.fromstring(content)
                texts = ["".join(p.itertext()) for p in root.iter() if p.tag.endswith("}p")]
                for t in texts:
                    if "for" in t or "endfor" in t:
                        print(f"[{name}] {t}")


