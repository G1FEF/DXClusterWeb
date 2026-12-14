# DXCluster.net translations

The site uses one static HTML file for each page and language. The pages are Home, Protocol, Cookies, Privacy, and Terms of Use. Translated homepages use names such as `es.html`, and the other pages add the language code, as in `protocol-es.html` and `privacy-es.html`.

Edit layout and links in `templates/`, English text and literal inline code in `messages.json`, and translated text in `locales/`. Keep numbered placeholders such as `{1}` in each translation. They insert the original commands and protocol values and can move to suit the translated sentence.

Run `python3 translations/build.py` from the site root to regenerate all 60 pages. The builder uses Python’s standard library. Serve the generated HTML files with `style.css` and `language.js` from the same directory.

The language menu links to the same page in each language. A first-party preference cookie restores the chosen language when someone returns to the bare homepage. All language URLs can be used directly and the menu works with JavaScript disabled.
