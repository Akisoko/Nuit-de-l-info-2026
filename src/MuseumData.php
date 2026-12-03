<?php

declare(strict_types=1);

namespace Horizon;

final class MuseumData
{
    public static function context(): array
    {
        $rooms = require __DIR__ . '/../data/rooms.php';
        $archives = require __DIR__ . '/../data/exhibits.php';
        $questions = require __DIR__ . '/../data/questions.php';

        $roomMap = array_column($rooms, null, 'id');
        $counts = array_count_values(array_column($archives, 'room'));
        foreach ($rooms as &$room) {
            $room['count'] = $counts[$room['id']] ?? 0;
        }
        unset($room);

        foreach ($archives as &$archive) {
            $room = $roomMap[$archive['room']];
            $archive['source'] = $archive['source'] ?? null;
            $archive['sourceName'] = $archive['sourceName'] ?? '';
            $future = empty($archive['source']);
            $archive['room_name'] = $room['name'];
            $archive['room_color'] = $room['color'];
            $archive['era'] = $future ? 'future' : 'real';
            $archive['kind'] = $future ? 'fiction prospective' : 'archive historique';
            $archive['status'] = $future ? 'FICTION' : 'HISTOIRE';
            $archive['detail_status'] = $future ? 'FICTION PROSPECTIVE' : 'FAIT HISTORIQUE';
        }
        unset($archive);

        return [
            'rooms' => $rooms,
            'scenes' => (require __DIR__ . '/../data/scenes.php')($rooms, $archives),
            'archives' => $archives,
            'questions' => $questions,
            'archive_count' => count($archives),
            'shared_project' => is_file(__DIR__ . '/../data/game-project.json') ? (string) file_get_contents(__DIR__ . '/../data/game-project.json') : '',
            'stylesheets' => ['base', 'hero', 'rooms', 'archives', 'workshop', 'dialogs', 'responsive', 'game', 'fullscreen', 'editor'],
        ];
    }
}
