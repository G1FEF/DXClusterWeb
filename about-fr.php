<?php

declare(strict_types=1);

require __DIR__ . '/contact-form.php';

$contact = dxcluster_contact_form('about-fr.php');
$fields = $contact['fields'];
?>
<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#101b2d">
  <title>À propos du site | DXCluster.net</title>
  <meta name="description" content="Présentation de DXCluster.net, de son équipe bénévole et des moyens de la contacter.">
  <link rel="canonical" href="https://www.dxcluster.net/about-fr.php">
  <link rel="icon" href="favicon.png" type="image/png" sizes="96x96">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" hreflang="bn" href="https://www.dxcluster.net/about-bn.php">
  <link rel="alternate" hreflang="zh-Hans" href="https://www.dxcluster.net/about-zh-hans.php">
  <link rel="alternate" hreflang="en" href="https://www.dxcluster.net/about.php">
  <link rel="alternate" hreflang="fi" href="https://www.dxcluster.net/about-fi.php">
  <link rel="alternate" hreflang="fr" href="https://www.dxcluster.net/about-fr.php">
  <link rel="alternate" hreflang="de" href="https://www.dxcluster.net/about-de.php">
  <link rel="alternate" hreflang="hi" href="https://www.dxcluster.net/about-hi.php">
  <link rel="alternate" hreflang="it" href="https://www.dxcluster.net/about-it.php">
  <link rel="alternate" hreflang="ja" href="https://www.dxcluster.net/about-ja.php">
  <link rel="alternate" hreflang="pt" href="https://www.dxcluster.net/about-pt.php">
  <link rel="alternate" hreflang="pa-Guru" href="https://www.dxcluster.net/about-pa.php">
  <link rel="alternate" hreflang="ru" href="https://www.dxcluster.net/about-ru.php">
  <link rel="alternate" hreflang="es" href="https://www.dxcluster.net/about-es.php">
  <link rel="alternate" hreflang="sv" href="https://www.dxcluster.net/about-sv.php">
  <link rel="alternate" hreflang="tr" href="https://www.dxcluster.net/about-tr.php">
  <link rel="alternate" hreflang="uk" href="https://www.dxcluster.net/about-uk.php">
  <link rel="alternate" hreflang="x-default" href="https://www.dxcluster.net/about.php">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="DXCluster.net">
  <meta property="og:title" content="À propos du site | DXCluster.net">
  <meta property="og:description" content="Présentation de DXCluster.net, de son équipe bénévole et des moyens de la contacter.">
  <meta property="og:url" content="https://www.dxcluster.net/about-fr.php">
  <meta property="og:locale" content="fr_FR">
  <meta property="og:image" content="https://www.dxcluster.net/social-preview.png">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="DXCluster.net">
  <script type="application/ld+json">{"@context": "https://schema.org", "@graph": [{"@type": ["AboutPage", "ContactPage"], "@id": "https://www.dxcluster.net/about-fr.php#webpage", "url": "https://www.dxcluster.net/about-fr.php", "name": "À propos du site | DXCluster.net", "description": "Présentation de DXCluster.net, de son équipe bénévole et des moyens de la contacter.", "inLanguage": "fr", "isPartOf": {"@id": "https://www.dxcluster.net/#website"}}]}</script>
  <link rel="stylesheet" href="style.css?v=806d5b6d4976">
  <script src="language.js?v=dced2fb67a14" defer></script>
</head>
<body id="top" class="policy-page">
  <a class="skip-link" href="#main">Aller au contenu</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="fr.html">
        <span class="brand-mark" aria-hidden="true"><span></span></span>
        <span>DX<span class="brand-accent">Cluster</span><span class="brand-domain">.net</span></span>
      </a>
      <nav aria-label="Navigation principale">
        <ul class="nav-list">
          <li><a href="fr.html#overview">Présentation</a></li>
          <li><a href="fr.html#network">Fonctionnement</a></li>
          <li><a href="protocol-fr.html">Protocole</a></li>
          <li><a href="fr.html#software">Logiciels</a></li>
          <li><a class="nav-connect" href="fr.html#connect">Se connecter <span aria-hidden="true">↗</span></a></li>
        </ul>
      </nav>
      <details class="language-picker">
        <summary><span class="visually-hidden">Langue </span><img src="flags/fr.png" alt="" width="20" height="14"> <span lang="fr">Français</span></summary>
        <ul>
          <li><a href="about-bn.php" lang="bn" hreflang="bn"><img src="flags/bd.png" alt="" width="20" height="14"> <span>বাংলা</span></a></li>
          <li><a href="about-zh-hans.php" lang="zh-Hans" hreflang="zh-Hans"><img src="flags/cn.png" alt="" width="20" height="14"> <span>简体中文</span></a></li>
          <li><a href="about.php" lang="en" hreflang="en"><img src="flags/gb.png" alt="" width="20" height="14"> <span>English</span></a></li>
          <li><a href="about-fi.php" lang="fi" hreflang="fi"><img src="flags/fi.png" alt="" width="20" height="14"> <span>Suomi</span></a></li>
          <li><a href="about-fr.php" lang="fr" hreflang="fr" aria-current="page"><img src="flags/fr.png" alt="" width="20" height="14"> <span>Français</span></a></li>
          <li><a href="about-de.php" lang="de" hreflang="de"><img src="flags/de.png" alt="" width="20" height="14"> <span>Deutsch</span></a></li>
          <li><a href="about-hi.php" lang="hi" hreflang="hi"><img src="flags/in.png" alt="" width="20" height="14"> <span>हिन्दी</span></a></li>
          <li><a href="about-it.php" lang="it" hreflang="it"><img src="flags/it.png" alt="" width="20" height="14"> <span>Italiano</span></a></li>
          <li><a href="about-ja.php" lang="ja" hreflang="ja"><img src="flags/jp.png" alt="" width="20" height="14"> <span>日本語</span></a></li>
          <li><a href="about-pt.php" lang="pt" hreflang="pt"><img src="flags/br.png" alt="" width="20" height="14"> <span>Português</span></a></li>
          <li><a href="about-pa.php" lang="pa-Guru" hreflang="pa-Guru"><img src="flags/in.png" alt="" width="20" height="14"> <span>ਪੰਜਾਬੀ</span></a></li>
          <li><a href="about-ru.php" lang="ru" hreflang="ru"><img src="flags/ru.png" alt="" width="20" height="14"> <span>Русский</span></a></li>
          <li><a href="about-es.php" lang="es" hreflang="es"><img src="flags/es.png" alt="" width="20" height="14"> <span>Español</span></a></li>
          <li><a href="about-sv.php" lang="sv" hreflang="sv"><img src="flags/se.png" alt="" width="20" height="14"> <span>Svenska</span></a></li>
          <li><a href="about-tr.php" lang="tr" hreflang="tr"><img src="flags/tr.png" alt="" width="20" height="14"> <span>Türkçe</span></a></li>
          <li><a href="about-uk.php" lang="uk" hreflang="uk"><img src="flags/ua.png" alt="" width="20" height="14"> <span>Українська</span></a></li>
        </ul>
      </details>
    </div>
  </header>

  <main id="main" class="section" tabindex="-1">
    <article class="container policy about">
      <h1>À propos du site</h1>
      <p class="about-intro">DXCluster.net est un guide destiné aux radioamateurs et aux écouteurs d’ondes courtes (SWL) qui s’intéressent au réseau DX Cluster et aux logiciels qui le font fonctionner, des premières implémentations aux logiciels actuels.</p>
      <p>Le site est maintenu collectivement par des radioamateurs. Pour toute communication au sujet du site, utilisez le formulaire de contact ci-dessous. Toute personne peut s’en servir pour proposer un ajout ou une correction.</p>
      <p>Nous avons utilisé l’intelligence artificielle pour traduire le site. Certaines traductions attendent encore une relecture complète et peuvent contenir des erreurs ou des omissions. Si vous en repérez, signalez-les à l’aide du formulaire ci-dessous.</p>

      <section id="contact-form" class="contact-section" aria-labelledby="contact-title">
        <h2 id="contact-title">Formulaire de contact</h2>
        <p>Veuillez écrire en anglais. L’équipe qui tient le site parle uniquement anglais.</p>
        <?php if ($contact['status'] === 'sent'): ?>
          <p class="form-status" role="status">Merci. Votre message a été transmis.</p>
        <?php elseif ($contact['status'] === 'captcha'): ?>
          <p class="form-status form-error" role="alert">Résolvez le nouveau calcul et renvoyez le formulaire.</p>
        <?php elseif ($contact['status'] === 'invalid'): ?>
          <p class="form-status form-error" role="alert">Indiquez votre nom, une adresse e-mail valide, un objet et un message. Résolvez le nouveau calcul avant de renvoyer le formulaire.</p>
        <?php elseif ($contact['status'] === 'unavailable'): ?>
          <p class="form-status form-error" role="alert">Votre message n’a pas pu être transmis. Réessayez plus tard.</p>
        <?php endif; ?>

        <?php if ($contact['token'] !== null): ?>
          <form class="contact-form" action="about-fr.php#contact-form" method="post">
            <input type="hidden" name="contact_token" value="<?= dxcluster_contact_escape($contact['token']) ?>">
            <div hidden>
              <input type="text" name="telephone" tabindex="-1" autocomplete="off">
            </div>
            <div>
              <label for="contact-name">Nom</label>
              <input type="text" id="contact-name" name="name" autocomplete="name"
                     maxlength="<?= DXCLUSTER_CONTACT_LIMITS['name'] ?>" required value="<?= dxcluster_contact_escape($fields['name']) ?>">
            </div>
            <div>
              <label for="contact-email">Adresse e-mail de contact</label>
              <input type="email" id="contact-email" name="email" autocomplete="email"
                     maxlength="<?= DXCLUSTER_CONTACT_LIMITS['email'] ?>" required value="<?= dxcluster_contact_escape($fields['email']) ?>">
            </div>
            <div class="contact-wide">
              <label for="contact-subject">Objet</label>
              <input type="text" id="contact-subject" name="subject"
                     maxlength="<?= DXCLUSTER_CONTACT_LIMITS['subject'] ?>" required value="<?= dxcluster_contact_escape($fields['subject']) ?>">
            </div>
            <div class="contact-wide">
              <label for="contact-message">Message</label>
              <textarea id="contact-message" name="message" rows="7"
                        maxlength="<?= DXCLUSTER_CONTACT_LIMITS['message'] ?>" required><?= dxcluster_contact_escape($fields['message']) ?></textarea>
            </div>
            <div class="contact-wide contact-actions">
              <div class="contact-captcha">
                <label for="contact-captcha">Calcul de contrôle : <span id="contact-question"><?= $contact['left'] ?> + <?= $contact['right'] ?> =</span></label>
                <input type="number" id="contact-captcha" name="captcha" min="2" max="18" inputmode="numeric"
                       autocomplete="off" required>
              </div>
              <button type="submit" class="button button-primary">Envoyer le message</button>
            </div>
          </form>
        <?php endif; ?>
      </section>

      <p class="about-hosting">Ce site est hébergé gratuitement par <a href="https://www.hamserve.uk" target="_blank" rel="noopener noreferrer">Hamserve UK</a>.</p>
    </article>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <a class="brand" href="fr.html">
        <span class="brand-mark" aria-hidden="true"><span></span></span>
        <span>DX<span class="brand-accent">Cluster</span><span class="brand-domain">.net</span></span>
      </a>
      <nav aria-label="Politiques du site">
        <ul class="footer-links">
          <li><a href="about-fr.php" aria-current="page">À propos du site</a></li>
          <li><a href="cookies-fr.html">Cookies</a></li>
          <li><a href="privacy-fr.html">Confidentialité</a></li>
          <li><a href="terms-of-use-fr.html">Conditions d’utilisation</a></li>
        </ul>
      </nav>
      <a class="back-to-top" href="#top">Retour en haut <span aria-hidden="true">↑</span></a>
    </div>
  </footer>
</body>
</html>
