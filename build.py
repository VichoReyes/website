from dataclasses import dataclass
import os
import re
import shutil
from typing import Literal
from jinja2 import Environment, FileSystemLoader
import markdown

POSTS_DIR = "_posts"
TEMPLATES_DIR = "templates"
OUTPUT_DIR = "public"
STATIC_DIRS = ["vendor", "images"]


@dataclass
class DestructuredPost:
    title: str
    content_lines: list[str]
    format: Literal["markdown", "gmi"]

    @property
    def excerpt(self) -> str:
        """Returns the first 3 lines of the content. Also demotes headers"""
        excerpt_lines = []
        nonemty = 0
        for line in self.content_lines:
            if line.startswith("```") or line.startswith("    "):
                break
            line = re.sub(r"^#+", "###", line)
            excerpt_lines.append(line)
            if line.strip() != "":
                nonemty += 1
            if nonemty >= 4:
                break
        excerpt_precompiled = "\n".join(excerpt_lines)
        if self.format == "markdown":
            return markdown.markdown(excerpt_precompiled)
        elif self.format == "gmi":
            return compile_gmi_to_html(excerpt_precompiled)
        else:
            raise ValueError(f"Unknown format: {self.format}")

    @property
    def full_content(self) -> str:
        """Returns the content including the title"""
        full_lines = [f"# {self.title}", ""] + self.content_lines
        return "\n".join(full_lines)

    def to_html(self) -> str:
        """Converts the content to HTML"""
        if self.format == "markdown":
            return markdown.markdown(self.full_content)
        elif self.format == "gmi":
            return compile_gmi_to_html(self.full_content)
        else:
            raise ValueError(f"Unknown format: {self.format}")


def destructure_post(contents: str, filename: str) -> DestructuredPost:
    """Gets title from .md or .gmi, as both start with a #
    then removes it from the contents"""
    lines = contents.splitlines()
    if filename.endswith(".md"):
        format = "markdown"
    elif filename.endswith(".gmi"):
        format = "gmi"
    else:
        raise ValueError(f"Unknown file format: {filename}")
    for i, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            return DestructuredPost(
                title=title,
                content_lines=lines[i + 1 :],
                format=format,
            )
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
            _, ext = os.path.splitext(link)
            if ext in [".jpg", ".png", ".gif", ".webp", ".jpeg"]:
                md_lines.append(f"![{text}]({link})")
            else:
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


def main():
    shutil.rmtree(OUTPUT_DIR, ignore_errors=True)
    os.makedirs(OUTPUT_DIR)
    env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))

    post_contexts = render_posts(env)
    make_indexes(post_contexts, env)
    copy_static()


def copy_static():
    for dir in STATIC_DIRS:
        dst = os.path.join(OUTPUT_DIR, dir)
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(dir, dst)


def make_indexes(post_contexts, env):
    """Creates index.html and all.html from posts"""
    index_context = {
        "title": "Index",
        "posts": post_contexts[:5],
    }
    template = env.get_template("index.html")
    rendered = template.render(index_context)
    out_path = os.path.join(OUTPUT_DIR, "index.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(rendered)
    all_posts_context = {
        "title": "All Posts",
        "posts": post_contexts,
    }
    template = env.get_template("all.html")
    rendered = template.render(all_posts_context)
    out_path = os.path.join(OUTPUT_DIR, "all.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(rendered)


def render_posts(env):
    """Renders from _posts/ to HTML in public/"""
    post_contexts = []
    template = env.get_template("post.html")
    for filename in os.listdir(POSTS_DIR):
        src_path = os.path.join(POSTS_DIR, filename)
        name, ext = os.path.splitext(filename)
        if ext not in [".md", ".gmi"]:
            continue
        with open(src_path, "r", encoding="utf-8") as f:
            file_contents = f.read()
        try:
            destructured = destructure_post(file_contents, filename)
        except Exception as e:
            print(f"{filename}: {e}")
            continue

        regex_match = re.match(r"^(\d{4}-\d{2}-\d{2})-(.+)\.", filename)
        assert (
            regex_match is not None
        ), f"Filename {filename} does not start with a date"
        date = regex_match.group(1)
        slug = regex_match.group(2)

        rendered = template.render(
            title=destructured.title,
            content=destructured.to_html(),
            filename=filename,
            date=date,
        )
        out_path = os.path.join(OUTPUT_DIR, slug, "index.html")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        post_contexts.append(
            {
                "title": destructured.title,
                "link": f"/{slug}",
                "excerpt": destructured.excerpt,
                "date": date,
            }
        )
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(rendered)
    return sorted(post_contexts, key=lambda x: x["date"], reverse=True)


if __name__ == "__main__":
    main()
