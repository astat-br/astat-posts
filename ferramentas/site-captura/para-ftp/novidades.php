<?php
/* Astat · recebe inscrições de novidades (site e Base de dados).
   Manda um email para contato@astat.com.br e guarda a lista em inscritos.csv,
   numa pasta fora do site público quando a hospedagem permite. */
date_default_timezone_set('America/Sao_Paulo');
$DESTINO = 'contato@astat.com.br';
$PERMITIDAS = ['https://astat.com.br', 'https://www.astat.com.br', 'https://dados.astat.com.br'];

$origemHttp = $_SERVER['HTTP_ORIGIN'] ?? '';
if (in_array($origemHttp, $PERMITIDAS, true)) {
  header("Access-Control-Allow-Origin: $origemHttp");
  header('Vary: Origin');
}
header('Content-Type: application/json; charset=utf-8');
function sai($cod, $ok, $erro = '') { http_response_code($cod); echo json_encode(['ok' => $ok, 'erro' => $erro]); exit; }

if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') { header('Access-Control-Allow-Methods: POST'); header('Access-Control-Allow-Headers: Content-Type'); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') sai(405, false, 'metodo');
if ($origemHttp !== '' && !in_array($origemHttp, $PERMITIDAS, true)) sai(403, false, 'origem');

if (($_POST['site'] ?? '') !== '') sai(200, true);            // campo-isca contra robôs

$email  = trim($_POST['email'] ?? '');
$nome   = trim(preg_replace('/[\r\n\t]+/', ' ', mb_substr($_POST['nome'] ?? '', 0, 80)));
$origem = substr(preg_replace('/[^a-z0-9\-]/', '', strtolower($_POST['origem'] ?? 'site')), 0, 40);
$aceite = ($_POST['aceite'] ?? '') === '1';
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 120) sai(422, false, 'email');
if (!$aceite) sai(422, false, 'aceite');

$pasta = dirname(__DIR__) . '/astat-novidades';
if (!is_dir($pasta)) @mkdir($pasta, 0700);
if (!is_writable($pasta)) {
  $pasta = __DIR__ . '/.astat-novidades';
  if (!is_dir($pasta)) @mkdir($pasta, 0700);
  @file_put_contents($pasta . '/.htaccess', "Require all denied\nDeny from all\n");
}

$trava = $pasta . '/t-' . substr(hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'astat'), 0, 16);
if (file_exists($trava) && time() - filemtime($trava) < 20) sai(429, false, 'espera');
@touch($trava);

$limpa = function ($v) { return preg_match('/^[=+\-@]/', $v) ? "'" . $v : $v; };
$f = @fopen($pasta . '/inscritos.csv', 'a');
if ($f) { fputcsv($f, [date('Y-m-d H:i:s'), $email, $limpa($nome), $origem]); fclose($f); }

$assunto = '=?UTF-8?B?' . base64_encode("Novidades Astat: novo inscrito ($origem)") . '?=';
$corpo = "Novo inscrito nas novidades da Astat.\n\nEmail: $email\nNome: " . ($nome ?: '-') . "\nOrigem: $origem\nData: " . date('d/m/Y H:i') . "\n\nAceitou receber emails da Astat.";
$cab = "From: Astat <$DESTINO>\r\nReply-To: $email\r\nContent-Type: text/plain; charset=UTF-8\r\n";
$enviado = @mail($DESTINO, $assunto, $corpo, $cab, '-f' . $DESTINO);

if (!$f && !$enviado) sai(500, false, 'servidor');
sai(200, true);
