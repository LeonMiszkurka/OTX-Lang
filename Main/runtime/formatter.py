def format_text(text, fmt):
    out = text
    if "color:green" in fmt:
        out = f"\033[92m{out}\033[0m"
    if "color:blue" in fmt:
        out = f"\033[94m{out}\033[0m"
    if "bold" in fmt:
        out = f"\033[1m{out}\033[0m"
    return out
