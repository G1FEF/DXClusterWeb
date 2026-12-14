# DXCluster.net translations

Home, Protocol, Cookies, Privacy, and Terms of Use are static HTML pages. About uses PHP for its contact form. Translated homepages use names such as `es.html`, and the other pages add the language code, as in `protocol-es.html`, `privacy-es.html`, and `about-es.php`.

Edit layout and links in `templates/`, English text and literal inline code in `messages.json`, and translated text in `locales/`. Keep numbered placeholders such as `{1}` in each translation. They insert the original commands and protocol values and can move to suit the translated sentence.

Run `python3 translations/build.py` from the site root to regenerate all 96 pages and `sitemap.xml`. Rebuild after editing `style.css` or `language.js` so the page links reflect the new asset versions. The builder uses Python’s standard library. Serve the generated HTML and PHP pages with `style.css`, `language.js`, the `flags/` directory, `contact-form.php`, and `contact-config.php`.

The language menu shows native names in English alphabetical order and links to the same page in each language. English is the default. A first-party preference cookie restores the chosen language when someone returns to the bare homepage. All language URLs can be used directly and the menu works with JavaScript disabled.

Serve `robots.txt`, `sitemap.xml`, `favicon.png`, and `social-preview.png` at the website root. The generated canonical and alternate URLs use the site origin defined in `build.py`.

## Contact form

Set `recipient` in `contact-config.php` to the mailbox that should receive website enquiries. Set `sender` to a From address permitted by the host. Replies go to the visitor’s supplied email address.

The About pages require PHP with sessions and a working `mail()` transport on the web host. The rest of the website can be served as static files.
