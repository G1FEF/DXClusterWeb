"""Generate the English and localized pages in the site root."""

from collections import Counter
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
from typing import NamedTuple


SOURCE = Path(__file__).resolve().parent
SITE = SOURCE.parent
ORIGIN = "https://www.dxcluster.net/"
SITE_NAME = "DXCluster.net"
SOCIAL_IMAGE = ORIGIN + "social-preview.png"


class Language(NamedTuple):
    english_name: str
    slug: str
    native_name: str
    menu_label: str
    flag_country: str


LANGUAGES = {
    "bn": Language("Bengali", "bn", "বাংলা", "ভাষা", "bd"),
    "zh-Hans": Language("Chinese (Simplified)", "zh-hans", "简体中文", "语言", "cn"),
    "en": Language("English", "en", "English", "Language", "gb"),
    "fi": Language("Finnish", "fi", "Suomi", "Kieli", "fi"),
    "fr": Language("French", "fr", "Français", "Langue", "fr"),
    "de": Language("German", "de", "Deutsch", "Sprache", "de"),
    "hi": Language("Hindi", "hi", "हिन्दी", "भाषा", "in"),
    "it": Language("Italian", "it", "Italiano", "Lingua", "it"),
    "ja": Language("Japanese", "ja", "日本語", "言語", "jp"),
    "pt": Language("Portuguese", "pt", "Português", "Idioma", "br"),
    "pa-Guru": Language("Punjabi", "pa", "ਪੰਜਾਬੀ", "ਭਾਸ਼ਾ", "in"),
    "ru": Language("Russian", "ru", "Русский", "Язык", "ru"),
    "es": Language("Spanish", "es", "Español", "Idioma", "es"),
    "sv": Language("Swedish", "sv", "Svenska", "Språk", "se"),
    "tr": Language("Turkish", "tr", "Türkçe", "Dil", "tr"),
    "uk": Language("Ukrainian", "uk", "Українська", "Мова", "ua"),
}
POLICY_SECTIONS = {
    "cookies": ("language", "contact", "choices"),
    "privacy": ("information", "linked-services", "rights"),
    "terms-of-use": ("site-use", "content", "rights"),
}
PAGES = ("index", "protocol", "about", *POLICY_SECTIONS)
FOOTER_PAGES = ("about", *POLICY_SECTIONS)
MESSAGE = re.compile(r"\{\{([a-z0-9-]+)\}\}")
INLINE = re.compile(r"\{([0-9]+)\}")
PAGE_LINK = re.compile(r'(?<=href=")(index\.html|protocol\.html|about\.php)(?=[#"])')
ICO_URL = "https://ico.org.uk/make-a-complaint/"


def page_path(page, language, *, canonical=False):
    extension = "php" if page == "about" else "html"
    if language == "en":
        return "" if canonical and page == "index" else f"{page}.{extension}"
    slug = LANGUAGES[language].slug
    return f"{slug}.html" if page == "index" else f"{page}-{slug}.{extension}"


def page_url(page, language):
    return ORIGIN + page_path(page, language, canonical=True)


def alternate_urls(page):
    return {**{choice: page_url(page, choice) for choice in LANGUAGES}, "x-default": page_url(page, "en")}


def search_metadata(page, language, catalog):
    if page == "index":
        title = catalog["dx-cluster-network-amateur-radio-spotting"]
        description = catalog["a-guide-to-the-worldwide-amateur-radio-dx"]
        social_description = catalog["how-amateur-radio-dx-spots-travel-how-to"]
    elif page == "protocol":
        title = catalog["protocol-dx-cluster-network"]
        description = catalog["a-field-by-field-dx-cluster-node-protocol"]
        social_description = catalog["the-original-packetcluster-peer-protocol-and-the-extensions"]
    else:
        title_key = "cookies-search-title" if page == "cookies" else f"{page}-title"
        title = f"{catalog[title_key]} | {SITE_NAME}"
        description = catalog[f"{page}-description"]
        social_description = description

    canonical = page_url(page, language)
    social_properties = {
        "type": "article" if page == "protocol" else "website",
        "site_name": SITE_NAME,
        "title": title,
        "description": social_description,
        "url": canonical,
        "locale": f"{language.split('-')[0]}_{LANGUAGES[language].flag_country.upper()}",
        "image": SOCIAL_IMAGE,
        "image:type": "image/png",
        "image:width": "1200",
        "image:height": "630",
        "image:alt": SITE_NAME,
    }
    lines = [
        f'<title>{escape(title)}</title>',
        f'<meta name="description" content="{escape(description)}">',
        f'<link rel="canonical" href="{canonical}">',
        '<link rel="icon" href="favicon.png" type="image/png" sizes="96x96">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    lines.extend(
        f'<link rel="alternate" hreflang="{choice}" href="{url}">'
        for choice, url in alternate_urls(page).items()
    )
    lines.extend(
        f'<meta property="og:{key}" content="{escape(value)}">'
        for key, value in social_properties.items()
    )

    website_id = f"{ORIGIN}#website"
    web_page = {
        "@type": ["AboutPage", "ContactPage"] if page == "about" else "WebPage",
        "@id": f"{canonical}#webpage",
        "url": canonical,
        "name": title,
        "description": description,
        "inLanguage": language,
        "isPartOf": {"@id": website_id},
    }
    if page == "protocol":
        web_page["mainEntity"] = {
            "@type": "TechArticle",
            "headline": title,
            "description": description,
            "inLanguage": language,
            "mainEntityOfPage": {"@id": web_page["@id"]},
        }

    entities = [web_page]
    if page == "index":
        entities.insert(0, {
            "@type": "WebSite",
            "@id": website_id,
            "name": SITE_NAME,
            "alternateName": "DX Cluster Network",
            "url": ORIGIN,
            "inLanguage": list(LANGUAGES),
        })
    structured_data = json.dumps({"@context": "https://schema.org", "@graph": entities}, ensure_ascii=False)
    structured_data = structured_data.replace("<", r"\u003c")
    lines.append(f'<script type="application/ld+json">{structured_data}</script>')
    return "\n  ".join(lines)


def sitemap():
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    for page in PAGES:
        alternates = [
            f'    <xhtml:link rel="alternate" hreflang="{language}" href="{url}" />'
            for language, url in alternate_urls(page).items()
        ]
        for language in LANGUAGES:
            lines.extend(["  <url>", f"    <loc>{page_url(page, language)}</loc>", *alternates, "  </url>"])
    return "\n".join([*lines, "</urlset>", ""])


def flag_image(country):
    return f'<img src="flags/{country}.png" alt="" width="20" height="14">'


def language_picker(page, language):
    current = LANGUAGES[language]
    lines = [
        '<details class="language-picker">',
        f'  <summary><span class="visually-hidden">{escape(current.menu_label)} </span>'
        f'{flag_image(current.flag_country)} <span lang="{language}">{escape(current.native_name)}</span></summary>',
        "  <ul>",
    ]
    for choice in sorted(LANGUAGES, key=lambda code: LANGUAGES[code].english_name):
        option = LANGUAGES[choice]
        active = ' aria-current="page"' if choice == language else ""
        lines.append(
            f'    <li><a href="{page_path(page, choice)}" lang="{choice}" hreflang="{choice}"{active}>'
            f'{flag_image(option.flag_country)} <span>{escape(option.native_name)}</span></a></li>'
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


def render_page(template, page, language, messages, catalog, asset_urls):
    template = PAGE_LINK.sub(lambda match: page_path(match[1].split(".")[0], language), template)
    template = template.replace("<!--site-language-picker-->", language_picker(page, language))
    links = []
    for footer_page in FOOTER_PAGES:
        active = ' aria-current="page"' if footer_page == page else ""
        links.append(f'<li><a href="{page_path(footer_page, language)}"{active}>{messages[f"{footer_page}-title"]}</a></li>')
    template = template.replace("<!--site-footer-links-->", "\n          ".join(links))
    values = {
        **messages,
        **asset_urls,
        "site-lang": language,
        "footer-home": "#top" if page == "index" else page_path("index", language),
        "about-path": page_path("about", language),
    }
    if page in POLICY_SECTIONS:
        values["policy-title"] = messages[f"{page}-title"]
        template = template.replace("<!--policy-sections-->", policy_sections(page, messages))
    template = MESSAGE.sub(lambda match: values[match[1]], template)
    return template.replace("<!--site-metadata-->", search_metadata(page, language, catalog))


def main():
    messages = json.loads((SOURCE / "messages.json").read_text(encoding="utf-8"))
    template_dir = SOURCE / "templates"
    footer = (template_dir / "footer.html").read_text(encoding="utf-8").rstrip()
    assets = {"stylesheet-url": "style.css", "language-script-url": "language.js"}
    asset_urls = {
        key: f"{name}?v={sha256((SITE / name).read_bytes()).hexdigest()[:12]}"
        for key, name in assets.items()
    }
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
            output[page_path(page, language)] = render_page(template, page, language, rendered, catalog, asset_urls)
    for path, contents in output.items():
        (SITE / path).write_text(contents, encoding="utf-8")
    (SITE / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print(f"Built {len(output)} pages in {len(LANGUAGES)} languages and sitemap.xml.")


if __name__ == "__main__":
    main()
