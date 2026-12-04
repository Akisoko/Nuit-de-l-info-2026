<?php

declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function replyCapsule(int $status, array $data): never
{
    http_response_code($status);
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE);
    exit;
}

$dir = getenv('HORIZON_COLLAB_DIR') ?: sys_get_temp_dir() . '/horizon-capsules-' . substr(hash('sha256', __DIR__), 0, 16);
if (!is_dir($dir) && !mkdir($dir, 0700, true) && !is_dir($dir)) {
    replyCapsule(500, ['error' => 'Stockage des capsules indisponible.']);
}

$path = $dir . '/capsules.json';
$lock = fopen($path . '.lock', 'c');
if (!$lock || !flock($lock, LOCK_EX)) {
    replyCapsule(500, ['error' => 'Verrou indisponible.']);
}

try {
    $rows = is_file($path) ? json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR) : [];
    if (!is_array($rows)) {
        $rows = [];
    }

    $method = $_SERVER['REQUEST_METHOD'] ?? 'GET';
    if ($method === 'GET') {
        replyCapsule(200, ['capsules' => $rows]);
    }
    if ($method !== 'POST') {
        replyCapsule(405, ['error' => 'Méthode non autorisée.']);
    }

    $raw = file_get_contents('php://input', false, null, 0, 4096);
    $body = json_decode((string) $raw, true, 512, JSON_THROW_ON_ERROR);
    $text = trim((string) ($body['text'] ?? ''));
    if ($text === '') {
        replyCapsule(400, ['error' => 'Message vide.']);
    }
    $text = function_exists('mb_substr') ? mb_substr($text, 0, 240) : substr($text, 0, 240);
    $title = trim((string) ($body['title'] ?? ''));
    $title = function_exists('mb_substr') ? mb_substr($title, 0, 80) : substr($title, 0, 80);
    $fragments = max(0, min(15, (int) ($body['fragments'] ?? 0)));

    array_unshift($rows, [
        'title' => $title,
        'text' => $text,
        'fragments' => $fragments,
        'date' => gmdate('Y-m-d'),
    ]);
    $rows = array_slice($rows, 0, 50);

    $tmp = tempnam($dir, 'cap-');
    if (!$tmp || file_put_contents($tmp, json_encode($rows, JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE)) === false || !rename($tmp, $path)) {
        if ($tmp && is_file($tmp)) {
            unlink($tmp);
        }
        replyCapsule(500, ['error' => 'Échec d’enregistrement.']);
    }

    replyCapsule(200, ['capsules' => $rows]);
} catch (JsonException) {
    replyCapsule(400, ['error' => 'JSON invalide.']);
} catch (Throwable) {
    replyCapsule(500, ['error' => 'Erreur serveur.']);
}
