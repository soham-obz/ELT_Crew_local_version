def extract_hql_from_readme(readme: str) -> str:
    hql_lines = []
    inside_code_block = False

    for line in readme.splitlines():
        if line.strip().startswith("```"):
            inside_code_block = not inside_code_block
            continue

        if inside_code_block:
            hql_lines.append(line)

    return "\n".join(hql_lines).strip()