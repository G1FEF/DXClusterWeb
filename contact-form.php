<?php

declare(strict_types=1);

const DXCLUSTER_CONTACT_LIMITS = [
    'name' => 100,
    'email' => 254,
    'subject' => 120,
    'message' => 5000,
];

function dxcluster_contact_escape(string $value): string
{
    return htmlspecialchars($value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function dxcluster_contact_value(string $field, int $limit): string
{
    $value = $_POST[$field] ?? '';
    if (!is_string($value) || strlen($value) > $limit * 4) {
        return '';
    }

    $controls = $field === 'message' ? '/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/' : '/[\x00-\x1F\x7F]/';
    if (preg_match($controls, $value)) {
        return '';
    }

    $value = trim($value, " \t\r\n");
    if (preg_match("/\A.{1,$limit}\z/su", $value) !== 1) {
        return '';
    }
    return $value;
}

function dxcluster_contact_send(array $fields): bool
{
    $config = require __DIR__ . '/contact-config.php';
    $recipient = $config['recipient'] ?? '';
    $sender = $config['sender'] ?? '';

    if (!function_exists('mail')
        || !filter_var($recipient, FILTER_VALIDATE_EMAIL)
        || !filter_var($sender, FILTER_VALIDATE_EMAIL)) {
        error_log('DXCluster.net contact form: configure a valid sender, recipient and PHP mail transport.');
        return false;
    }

    // Keep each UTF-8 encoded word under the MIME limit without splitting a character.
    preg_match_all('/.{1,10}/u', '[DXCluster.net] ' . $fields['subject'], $chunks);
    $subject = implode(' ', array_map(
        static fn (string $chunk): string => '=?UTF-8?B?' . base64_encode($chunk) . '?=',
        $chunks[0]
    ));
    $message = str_replace(["\r\n", "\r"], "\n", $fields['message']);
    $body = "Name: {$fields['name']}\n"
        . "Contact email: {$fields['email']}\n"
        . "Subject: {$fields['subject']}\n\n"
        . $message . "\n";

    $sent = @mail($recipient, $subject, quoted_printable_encode(str_replace("\n", "\r\n", $body)), [
        'From' => "DXCluster.net <{$sender}>",
        'Reply-To' => $fields['email'],
        'MIME-Version' => '1.0',
        'Content-Type' => 'text/plain; charset=UTF-8',
        'Content-Transfer-Encoding' => 'quoted-printable',
    ]);
    if (!$sent) {
        error_log('DXCluster.net contact form: the mail transport did not accept the message.');
    }
    return $sent;
}

function dxcluster_contact_form(string $page): array
{
    $method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
    header('Cache-Control: no-store');

    if (!in_array($method, ['GET', 'HEAD', 'POST'], true)) {
        header('Allow: GET, HEAD, POST');
        http_response_code(405);
        exit;
    }
    if ($method === 'POST' && ($_POST['telephone'] ?? '') !== '') {
        header("Location: {$page}#contact-form", true, 303);
        exit;
    }

    $fields = array_fill_keys(array_keys(DXCLUSTER_CONTACT_LIMITS), '');
    $view = ['fields' => $fields, 'status' => null, 'token' => null];
    session_name('dxcluster_contact');
    if (!@session_start([
        'use_strict_mode' => 1,
        'use_only_cookies' => 1,
        'cookie_lifetime' => 0,
        'cookie_httponly' => 1,
        'cookie_secure' => !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off',
        'cookie_samesite' => 'Lax',
        'cache_limiter' => '',
    ])) {
        http_response_code(503);
        $view['status'] = 'unavailable';
        return $view;
    }

    $now = time();
    $challenges = array_filter(
        $_SESSION['contact_challenges'] ?? [],
        static fn (array $challenge): bool => $challenge['expires'] >= $now
    );

    if ($method === 'POST') {
        foreach (DXCLUSTER_CONTACT_LIMITS as $field => $limit) {
            $fields[$field] = dxcluster_contact_value($field, $limit);
        }
        $token = $_POST['contact_token'] ?? '';
        $answer = $_POST['captcha'] ?? '';
        $challenge = null;
        if (is_string($token) && preg_match('/\A[0-9a-f]{32}\z/', $token)) {
            $challenge = $challenges[$token] ?? null;
            unset($challenges[$token]);
        }

        if ($challenge === null || $challenge['page'] !== $page
            || !is_string($answer) || !preg_match('/\A[0-9]{1,2}\z/', $answer)
            || (int) $answer !== $challenge['answer']) {
            $view['status'] = 'captcha';
            http_response_code(422);
        } elseif (in_array('', $fields, true) || !filter_var($fields['email'], FILTER_VALIDATE_EMAIL)) {
            $view['status'] = 'invalid';
            http_response_code(422);
        } else {
            // The session lock keeps another request from using the same challenge.
            $_SESSION['contact_challenges'] = $challenges;
            if (dxcluster_contact_send($fields)) {
                $_SESSION['contact_sent'][$page] = true;
                session_write_close();
                header("Location: {$page}#contact-form", true, 303);
                exit;
            }
            $view['status'] = 'unavailable';
            http_response_code(503);
        }
        $view['fields'] = $fields;
    } elseif (!empty($_SESSION['contact_sent'][$page])) {
        unset($_SESSION['contact_sent'][$page]);
        $view['status'] = 'sent';
    }

    $token = bin2hex(random_bytes(16));
    $left = random_int(1, 9);
    $right = random_int(1, 9);
    $challenges[$token] = ['page' => $page, 'answer' => $left + $right, 'expires' => $now + 1800];
    $_SESSION['contact_challenges'] = array_slice($challenges, -8, null, true);
    session_write_close();

    $view['token'] = $token;
    return $view + ['left' => $left, 'right' => $right];
}
