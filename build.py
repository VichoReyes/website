import os
import re
import shutil
from jinja2 import Environment, FileSystemLoader
import markdown

POSTS_DIR = "_posts"
TEMPLATES_DIR = "templates"
OUTPUT_DIR = "public"
STATIC_DIRS = ["vendor", "images"]


def get_title(contents: str, filename: str) -> str:
    """Gets title from .md or .gmi, as both start with a #"""
    lines = contents.splitlines()
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError(f"Title not found in {filename}")


def compile_gmi_to_html(content: str) -> str:
    lines = content.splitlines()
    md_lines = []
    while lines:
        line = lines.pop(0)
        if line.startswith("```"):
            # code block
            while lines:
                line = lines.pop(0)
                if line.startswith("```"):
                    break
                md_lines.append("    " + line)
            else:
                raise ValueError(f"Unmatched code block")
            continue
        link_match = re.match(r"=>\s+([^\s]+)(\s+.+)?$", line)
        if link_match:
            link = link_match.group(1).strip()
            text = link_match.group(2).strip() if link_match.group(2) else "link"
            md_lines.append(f"")
            md_lines.append(f"[{text}]({link})")
            md_lines.append(f"")
        elif line.startswith("* "):
            # list item
            md_lines.append(f"- {line[1:].strip()}")
        elif line.startswith("####"):
            raise ValueError(f"contains header with more than 3 hashes")
        else:
            md_lines.append(line)

    html = markdown.markdown("\n".join(md_lines))
    return html


def render_with_template(context, template_env):
    template = template_env.get_template("base.html")
    return template.render(**context)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))

    render_posts(env)
    copy_static()


def copy_static():
    for dir in STATIC_DIRS:
        dst = os.path.join(OUTPUT_DIR, dir)
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(dir, dst)


def render_posts(env):
    """Renders from _posts/ to HTML in public/"""
    for filename in os.listdir(POSTS_DIR):
        src_path = os.path.join(POSTS_DIR, filename)
        name, ext = os.path.splitext(filename)
        if ext not in [".md", ".gmi"]:
            continue
        with open(src_path, "r", encoding="utf-8") as f:
            file_contents = f.read()
        html_content = ""
        try:
            if ext == ".md":
                html_content = markdown.markdown(file_contents)
            elif ext == ".gmi":
                html_content = compile_gmi_to_html(file_contents)
        except Exception as e:
            print(f"{filename}: {e}")
            continue
        if not html_content:
            print(f"{filename} couldn't be converted to HTML")
            continue
        title = get_title(file_contents, filename)

        rendered = render_with_template(
            {
                "title": title,
                "content": html_content,
                "filename": filename,
            },
            env,
        )
        out_path = os.path.join(OUTPUT_DIR, f"{name}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(rendered)


if __name__ == "__main__":
    main()
