from __future__ import annotations
from pathlib import Path
from typing import Any, Dict
from jinja2 import Environment, FileSystemLoader, select_autoescape


def render_enhanced_page(article: Dict[str, Any], template_dir: str, output_path: str) -> None:
    env = Environment(
        loader=FileSystemLoader(template_dir),
        autoescape=select_autoescape(["html", "j2"]),
    )
    tmpl = env.get_template("enhanced_page.html.j2")
    insights = article.get("insights") if isinstance(article, dict) else None
    html = tmpl.render(article=article, insights=insights, show_comments=insights is not None)
    Path(output_path).write_text(html, encoding="utf-8")
