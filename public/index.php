<?php

declare(strict_types=1);

use Horizon\MuseumController;
use Twig\Environment;
use Twig\Loader\FilesystemLoader;

$root = dirname(__DIR__);
$autoload = $root . '/vendor/autoload.php';

if (!is_file($autoload)) {
    http_response_code(503);
    header('Content-Type: text/plain; charset=UTF-8');
    exit("Dépendances manquantes : exécutez composer install à la racine du projet.\n");
}

require $autoload;

$twig = new Environment(new FilesystemLoader($root . '/templates'), [
    'autoescape' => 'html',
    'strict_variables' => true,
    'cache' => false,
]);

header('Content-Type: text/html; charset=UTF-8');
echo (new MuseumController($twig))->index();
