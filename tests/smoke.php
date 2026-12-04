<?php
declare(strict_types=1);
use Horizon\MuseumController;
use Twig\Environment;
use Twig\Loader\FilesystemLoader;
require dirname(__DIR__).'/vendor/autoload.php';
$twig = new Environment(new FilesystemLoader(dirname(__DIR__).'/templates'), ['autoescape'=>'html','strict_variables'=>true,'cache'=>false]);
$html = (new MuseumController($twig))->index();
if (!preg_match('~<script id="project-data" type="application/json">(.*?)</script>~s', $html, $m)) {exit(1);}
$p = json_decode($m[1], true, 512, JSON_THROW_ON_ERROR);
$checks=[
    'Version'=>$p['version']===2,
    'Scènes'=>count($p['scenes'])>=6,
    'Objets'=>count($p['items'])>=12,
    'Combinaisons'=>count($p['combos']??[])>=1,
    'Événements'=>count($p['events'])>0,
    'Navigation 2D'=>count(array_filter($p['scenes']??[],fn($s)=>!empty($s['walkMesh']['outer'])))>=6,
    'Moteur'=>str_contains($html,'assets/engine/main.js'),
];
foreach($checks as $n=>$ok) echo ($ok?'[OK] ':'[ERREUR] ').$n.PHP_EOL;
exit(in_array(false,$checks,true)?1:0);
