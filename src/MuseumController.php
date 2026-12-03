<?php

declare(strict_types=1);

namespace Horizon;

use Twig\Environment;

final class MuseumController
{
    public function __construct(private Environment $twig) {}

    public function index(): string
    {
        return $this->twig->render('pages/museum.html.twig', MuseumData::context());
    }
}
