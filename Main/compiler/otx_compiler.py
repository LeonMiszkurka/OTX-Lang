import json
import re

def compile_otx(path):
    instructions = []
    lines = open(path).read().splitlines()

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        if not line or line.startswith("#"):
            i += 1
            continue

        # ------------------------
        # PRINT
        # ------------------------
        if line.startswith("print"):
            text = re.search(r'\("(.*?)"\)', line)
            fmt = ""
            if "<" in line:
                fmt = line[line.find("<"):]

            instructions.append({
                "type": "print",
                "text": text.group(1) if text else "",
                "format": fmt
            })

        # ------------------------
        # CREATE APP
        # ------------------------
        elif line.startswith("create app"):
            id_match = re.search(r'id\s*=\s*(\d+)', line)
            name_match = re.search(r'name\s*=\s*"([^"]+)"', line)

            if not id_match or not name_match:
                raise SyntaxError(f"Invalid create app syntax: {line}")

            instructions.append({
                "type": "create_app",
                "id": int(id_match.group(1)),
                "name": name_match.group(1)
            })

        # ------------------------
        # EDIT APP
        # ------------------------
        elif line.startswith("edit app"):
            geom_match = re.search(r'geom\s+(\d+),(\d+)', line)
            title_match = re.search(r'title\s+"([^"]+)"', line)

            if not geom_match or not title_match:
                raise SyntaxError(f"Invalid edit app syntax: {line}")

            instructions.append({
                "type": "edit_app",
                "w": int(geom_match.group(1)),
                "h": int(geom_match.group(2)),
                "title": title_match.group(1)
            })

        # ------------------------
        # BUTTON
        # ------------------------
        elif line.startswith("button"):
            id_match = re.search(r'id\s*=\s*(\d+)', line)
            name_match = re.search(r'name\s*=\s*"([^"]+)"', line)

            instructions.append({
                "type": "button",
                "id": int(id_match.group(1)),
                "name": name_match.group(1)
            })

        # ------------------------
        # ON CLICK
        # ------------------------
        elif line.startswith("on click"):
            btn_id = int(line.split()[2].replace(":",""))
            i += 1
            action = lines[i].strip()

            text = re.search(r'\("(.*?)"\)', action)

            instructions.append({
                "type": "on_click",
                "id": btn_id,
                "text": text.group(1) if text else ""
            })

        i += 1

    json.dump(instructions, open("program.opf", "w"), indent=2)
    return "program.opf"
