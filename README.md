# DXCluster.net

[DXCluster.net](https://www.dxcluster.net/) is a reference for radio amateurs and shortwave listeners interested in the DX Cluster network. It explains how DX spots travel between nodes, lists historical and current cluster software, and documents the original AK1A PacketCluster peer protocol and the extensions used by newer software such as DXSpider.

## Build and preview

Run these commands from the repository root with Python 3 and PHP installed.

```sh
python3 translations/build.py
php -S 127.0.0.1:8000
```

Open the [local home page](http://127.0.0.1:8000/) or the [local About page](http://127.0.0.1:8000/about.php). The build uses Python’s standard library and generates 96 pages in 16 languages plus `sitemap.xml`. The generated files are committed so the web host can serve them directly.

Edit the [page templates](translations/templates/), [English text](translations/messages.json), or [translation catalogs](translations/locales/), then regenerate the site and commit the resulting changes. Shared styles are in [style.css](style.css). See the [translation guide](translations/README.md) for filename conventions and how to preserve placeholders.

## Hosting and contact form

Serve `index.html` at `/` and publish the generated HTML and PHP pages alongside `style.css`, `language.js`, `flags/`, `favicon.png`, `social-preview.png`, `robots.txt`, and `sitemap.xml`. The canonical URLs and language alternates use `https://www.dxcluster.net/` as their origin.

The About pages use [contact-form.php](contact-form.php) and require PHP sessions and a working PHP mail transport. Set `recipient` and `sender` in [contact-config.php](contact-config.php) to the receiving mailbox and an address permitted by the host. Replies go to the visitor’s supplied email address. Use a test mailbox or a local mail capture when testing submissions.

Use the [website contact form](https://www.dxcluster.net/about.php#contact-form) to suggest additions, request corrections, or report translation errors. Please write in English.
