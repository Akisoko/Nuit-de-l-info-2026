<?php

declare(strict_types=1);

namespace Horizon;

use Twig\Environment;

final class MuseumController
{
    public function __construct(private Environment $twig) {}

    public function index(): string
    {
        if (isset($_GET['legacy'])) {
            return $this->twig->render('pages/museum.html.twig', MuseumData::context());
        }

        $project = json_decode((string) file_get_contents(__DIR__ . '/../data/game-v7.json'), true, 512, JSON_THROW_ON_ERROR);
        return $this->twig->render('pages/studio.html.twig', [
            'engine_project' => json_encode($project, JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT | JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR),
        ]);
    }
}
