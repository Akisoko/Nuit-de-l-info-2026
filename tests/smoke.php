<?php

declare(strict_types=1);

use Horizon\MuseumData;
use Horizon\MuseumController;
use Twig\Environment;
use Twig\Loader\FilesystemLoader;

require dirname(__DIR__) . '/vendor/autoload.php';

$context = MuseumData::context();
$twig = new Environment(new FilesystemLoader(dirname(__DIR__) . '/templates'), [
    'autoescape' => 'html',
    'strict_variables' => true,
    'cache' => false,
]);
$html = (new MuseumController($twig))->index();
$checks = [
    'Nombre de scènes' => substr_count($html, 'data-scene=') === count($context['scenes']),
    'Archives' => substr_count($html, 'data-archive=') === $context['archive_count'],
    'Fiches' => substr_count($html, 'data-detail=') === $context['archive_count'],
    'Quiz' => substr_count($html, 'data-question ') === count($context['questions']),
    'JavaScript' => str_contains($html, 'src="assets/js/app.js"'),
];
foreach ($checks as $name => $ok) {
    echo ($ok ? '[OK] ' : '[ERREUR] ') . $name . PHP_EOL;
}
exit(in_array(false, $checks, true) ? 1 : 0);
