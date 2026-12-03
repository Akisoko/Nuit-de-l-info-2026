<?php
declare(strict_types=1);
// Flat 2D stage coordinates, 1200 x 680. Ground level = 575.
return static function (array $rooms, array $archives): array {
    $descriptions = [
        'science' => 'Le ciel ne s’est pas agrandi. C’est notre regard qui a changé.',
        'health' => 'Dans cette salle, les petites choses ont sauvé de grandes vies.',
        'planet' => 'Une planète n’est pas un objet que l’on peut remplacer.',
        'people' => 'Personne ne construit l’avenir tout seul.',
    ];
    $spot = static fn(string $type, string $target, string $label, int $x, int $y, int $w, int $h, string $year='', string $number='', string $era=''): array => compact('type','target','label','x','y','w','h','year','number','era');
    $door = static fn(string $target,string $label,int $x,int $y,int $w,int $h): array => $spot('door',$target,$label,$x,$y,$w,$h);
    $hall = ['id'=>'hall','name'=>'Le vestibule','number'=>'00','description'=>'Vous vous réveillez dans un musée désert. Une archiviste semble vous attendre.','spots'=>[]];
    foreach ($rooms as $i=>$room) $hall['spots'][] = $door($room['id'],$room['name'],55+225*$i,183,145,320);
    $hall['spots'][] = $door('atelier','Atelier',1040,218,120,285);
    $hall['spots'][] = $spot('npc','curator','L’archiviste',902,315,120,265);
    $scenes=[$hall];
    foreach ($rooms as $i=>$room) {
        $next=$rooms[$i+1]??['id'=>'atelier','name'=>'Atelier'];
        $scene=['id'=>$room['id'],'name'=>$room['name'],'number'=>sprintf('%02d',$i+1),'description'=>$descriptions[$room['id']],'spots'=>[$door('hall','Vestibule',25,227,111,270)]];
        $j=0;
        foreach ($archives as $archive) {
            if($archive['room']!==$room['id']) continue;
            $scene['spots'][]=$spot('archive',$archive['id'],$archive['title'],190+270*$j,147,238,350,(string)$archive['year'],sprintf('%02d',++$j),$archive['era']);
        }
        $scene['spots'][]=$door($next['id'],$next['name'],1064,227,111,270);
        $scenes[]=$scene;
    }
    $scenes[]=['id'=>'atelier','name'=>'L’atelier des visiteurs','number'=>'05','description'=>'Le futur attend votre réponse. Que voulez-vous laisser derrière vous ?','spots'=>[
        $door('hall','Vestibule',25,227,111,270),
        $spot('activity','quiz','Terminal de mémoire',220,140,330,365),
        $spot('activity','capsule','Capsule temporelle',650,140,330,365),
        $door('people','Coopérer',1064,227,111,270),
    ]];
    return $scenes;
};
