<?php
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
function reply(int $status, array $data): never { http_response_code($status); echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE); exit; }
$key = getenv('HORIZON_COLLAB_KEY');
if (!$key || strlen($key) < 12) reply(503, ['error'=>'Collaboration désactivée : configurez HORIZON_COLLAB_KEY (12 caractères minimum).']);
if (!hash_equals($key, $_SERVER['HTTP_X_HORIZON_KEY'] ?? '')) reply(403, ['error'=>'Clé de collaboration incorrecte.']);
$room = $_GET['room'] ?? '';
if (!is_string($room) || !preg_match('/^[a-zA-Z0-9_-]{1,60}$/D', $room)) reply(400, ['error'=>'Nom de projet invalide (lettres, chiffres, tirets).']);
$method = $_SERVER['REQUEST_METHOD'];
if (!in_array($method, ['GET','POST'], true)) reply(405, ['error'=>'Méthode non autorisée.']);
// Store outside the document root by default; configurable for persistent installations.
$dir = getenv('HORIZON_COLLAB_DIR') ?: sys_get_temp_dir() . '/horizon-collab-' . substr(hash('sha256', __DIR__),0,16);
if (!is_dir($dir) && !mkdir($dir, 0700, true) && !is_dir($dir)) reply(500,['error'=>'Stockage partagé inaccessible.']);
$path = $dir . '/' . $room . '.json';
$lock = fopen($path . '.lock','c');
if (!$lock || !flock($lock, LOCK_EX)) reply(500,['error'=>'Verrou indisponible.']);
try {
    $state = is_file($path) ? json_decode((string)file_get_contents($path), true, 512, JSON_THROW_ON_ERROR) : ['revision'=>0,'project'=>null,'log'=>[]];
    if ($method === 'GET') reply(200,$state);
    if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0) > 40 * 1024 * 1024) reply(413,['error'=>'Projet trop volumineux (40 Mio maximum).']);
    $raw = file_get_contents('php://input',false,null,0,40*1024*1024+1);
    if ($raw === false || strlen($raw)>40*1024*1024) reply(413,['error'=>'Projet trop volumineux.']);
    $body = json_decode($raw,true,512,JSON_THROW_ON_ERROR);
    if (!is_array($body) || !is_int($body['revision']??null) || !is_string($body['name']??null) || trim($body['name'])==='' || strlen($body['name'])>120) reply(400,['error'=>'Publication invalide.']);
    if ($body['revision'] !== $state['revision']) reply(409,['error'=>'Conflit : le serveur est à la révision '.$state['revision'].'. Exportez votre travail avant de récupérer la nouvelle version.']);
    $p=$body['project']??null;
    if (!is_array($p) || ($p['version']??null)!==2 || !is_string($p['title']??null)) reply(400,['error'=>'Projet invalide.']);
    foreach(['assets','actors','items','variables','scenes','events','dialogues','combos','timelines','scripts','interfaces'] as $table) if (!is_array($p[$table]??null) || !array_is_list($p[$table]) || count($p[$table])>2000) reply(400,['error'=>'Collection invalide : '.$table]);
    $state['revision']++;
    $state['project']=$p;
    $state['log'][]=['revision'=>$state['revision'],'name'=>trim($body['name']),'date'=>gmdate('c')];
    $state['log']=array_slice($state['log'],-100);
    $tmp=tempnam($dir,'publish-');
    if (!$tmp || file_put_contents($tmp,json_encode($state,JSON_THROW_ON_ERROR|JSON_UNESCAPED_UNICODE))===false || !rename($tmp,$path)) { if ($tmp && is_file($tmp)) unlink($tmp); reply(500,['error'=>'Échec de sauvegarde.']); }
    reply(200,['revision'=>$state['revision'],'log'=>$state['log']]);
} catch (JsonException $e) { reply(400,['error'=>'JSON invalide.']); } catch (Throwable $e) { reply(500,['error'=>'Échec du stockage.']); }
