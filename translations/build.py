"""Generate the English and localized static pages in the site root."""

from collections import Counter
from html import escape
import json
from pathlib import Path
import re


SOURCE = Path(__file__).resolve().parent
SITE = SOURCE.parent
ORIGIN = "https://www.dxcluster.net/"
LANGUAGES = {
    "zh-Hans": ("zh-hans", "简体中文", "语言"),
    "es": ("es", "Español", "Idioma"),
    "en": ("en", "English", "Language"),
    "hi": ("hi", "हिन्दी", "भाषा"),
    "pt": ("pt", "Português", "Idioma"),
    "bn": ("bn", "বাংলা", "ভাষা"),
    "pa-Guru": ("pa", "ਪੰਜਾਬੀ", "ਭਾਸ਼ਾ"),
    "ru": ("ru", "Русский", "Язык"),
    "ja": ("ja", "日本語", "言語"),
    "tr": ("tr", "Türkçe", "Dil"),
    "fr": ("fr", "Français", "Langue"),
    "de": ("de", "Deutsch", "Sprache"),
}
POLICY_SECTIONS = {
    "cookies": ("language", "choices"),
    "privacy": ("information", "linked-services", "rights"),
    "terms-of-use": ("site-use", "content", "rights"),
}
PAGES = ("index", "protocol", *POLICY_SECTIONS)
MESSAGE = re.compile(r"\{\{([a-z0-9-]+)\}\}")
INLINE = re.compile(r"\{([0-9]+)\}")
PAGE_LINK = re.compile(r'(?<=href=")(index|protocol)\.html(?=[#"])')
OG_URL = re.compile(r'(?<=<meta property="og:url" content=")[^"]+')
ICO_URL = "https://ico.org.uk/make-a-complaint/"


def page_path(page, language, *, canonical=False):
    if language == "en":
        return "" if canonical and page == "index" else f"{page}.html"
    slug = LANGUAGES[language][0]
    return f"{slug}.html" if page == "index" else f"{page}-{slug}.html"


def page_url(page, language):
    return ORIGIN + page_path(page, language, canonical=True)


def language_metadata(page, language):
    lines = [f'<link rel="canonical" href="{page_url(page, language)}">']
    lines.extend(
        f'<link rel="alternate" hreflang="{choice}" href="{page_url(page, choice)}">'
        for choice in LANGUAGES
    )
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{page_url(page, "en")}">')
    return "\n  ".join(lines)


def language_picker(page, language):
    _, current, label = LANGUAGES[language]
    lines = [
        '<details class="language-picker">',
        f'  <summary><span class="visually-hidden">{escape(label)} </span><span lang="{language}">{escape(current)}</span></summary>',
        "  <ul>",
    ]
    for choice, (_, label, _) in LANGUAGES.items():
        active = ' aria-current="page"' if choice == language else ""
        lines.append(
            f'    <li><a href="{page_path(page, choice)}" lang="{choice}" hreflang="{choice}"{active}>{escape(label)}</a></li>'
        )
    lines.extend(["  </ul>", "</details>"])
    return "\n      ".join(lines)


def load_catalog(language, messages):
    if language == "en":
        return {key: entry["text"] for key, entry in messages.items()}
    catalog = json.loads((SOURCE / "locales" / f"{language}.json").read_text(encoding="utf-8"))
    if catalog.keys() != messages.keys():
        raise ValueError(f"{language}: missing {sorted(messages.keys() - catalog.keys())}, "
                         f"unexpected {sorted(catalog.keys() - messages.keys())}")
    return catalog


def render_messages(language, messages, catalog):
    rendered = {}
    for key, entry in messages.items():
        value = catalog[key]
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{language}: empty or invalid message {key}")
        inline = entry.get("inline", ())
        expected = Counter(str(index) for index in range(1, len(inline) + 1))
        if Counter(INLINE.findall(value)) != expected:
            raise ValueError(f"{language}: incorrect inline placeholders for {key}")
        if language == "en" and "english_html" in entry:
            rendered[key] = entry["english_html"]
        else:
            rendered[key] = INLINE.sub(lambda match: inline[int(match[1]) - 1], escape(value))
    return rendered


def policy_sections(page, messages):
    sections = []
    for section in POLICY_SECTIONS[page]:
        key = f"{page}-{section}"
        content = f'        <h2 id="{section}">{messages[f"{key}-title"]}</h2>\n'
        content += f'        <p>{messages[f"{key}-body"]}</p>'
        if key == "privacy-rights":
            content += (f'\n        <p><a href="{ICO_URL}" target="_blank" rel="noopener noreferrer">'
                        f'{messages["privacy-ico-link"]} <span aria-hidden="true">↗</span></a></p>')
        sections.append(f'      <section aria-labelledby="{section}">\n{content}\n      </section>')
    return "\n".join(sections)


def render_page(template, page, language, messages):
    template = PAGE_LINK.sub(lambda match: page_path(match[1], language), template)
    template = OG_URL.sub(page_url(page, language), template, count=1)
    template = template.replace("<!--site-alternates-->", language_metadata(page, language))
    template = template.replace("<!--site-language-picker-->", language_picker(page, language))
    links = []
    for policy in POLICY_SECTIONS:
        active = ' aria-current="page"' if policy == page else ""
        links.append(f'<li><a href="{page_path(policy, language)}"{active}>{messages[f"{policy}-title"]}</a></li>')
    template = template.replace("<!--site-footer-links-->", "\n          ".join(links))
    values = {
        **messages,
        "site-lang": language,
        "footer-home": "#top" if page == "index" else page_path("index", language),
    }
    if page in POLICY_SECTIONS:
        values["policy-title"] = messages[f"{page}-title"]
        values["policy-description"] = messages[f"{page}-description"]
        template = template.replace("<!--policy-sections-->", policy_sections(page, messages))
    return MESSAGE.sub(lambda match: values[match[1]], template)


def main():
    messages = json.loads((SOURCE / "messages.json").read_text(encoding="utf-8"))
    template_dir = SOURCE / "templates"
    footer = (template_dir / "footer.html").read_text(encoding="utf-8").rstrip()
    templates = {}
    for page in PAGES:
        template_name = "policy" if page in POLICY_SECTIONS else page
        template = (template_dir / f"{template_name}.html").read_text(encoding="utf-8")
        templates[page] = template.replace("  <!--site-footer-->", footer)
    output = {}
    for language in LANGUAGES:
        catalog = load_catalog(language, messages)
        rendered = render_messages(language, messages, catalog)
        for page, template in templates.items():
            output[page_path(page, language)] = render_page(template, page, language, rendered)
    for path, contents in output.items():
        (SITE / path).write_text(contents, encoding="utf-8")
    print(f"Built {len(output)} static pages in {len(LANGUAGES)} languages.")


if __name__ == "__main__":
    main()
