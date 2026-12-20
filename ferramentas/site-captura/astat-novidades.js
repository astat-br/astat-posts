/* Astat · captação de emails, sem serviço de terceiros.
   1. Links de download com data-novidades="origem": abre uma janela opcional; o download começa de qualquer jeito.
   2. Formulários <form data-novidades-form="origem">: inscrição direta (ex.: Base de dados).
   As respostas vão para https://astat.com.br/novidades.php, que manda email para contato@astat.com.br. */
(function () {
  var URL = "https://astat.com.br/novidades.php";
  var css =
    ".anv-f{display:grid;gap:10px;font-family:'Schibsted Grotesk',system-ui,sans-serif}" +
    ".anv-f input[type=text],.anv-f input[type=email]{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:12px 14px;border:2px solid #D5DAE6;border-radius:10px;background:#fff;color:#141414}" +
    ".anv-f input:focus{outline:none;border-color:#14245E}" +
    ".anv-ck{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:#33384A;cursor:pointer}.anv-ck input{width:18px;height:18px;margin:1px 0 0;accent-color:#14245E}" +
    ".anv-ok{font:700 15px 'Space Mono',monospace;background:#14245E;color:#fff;border:0;border-radius:10px;padding:13px 18px;cursor:pointer}.anv-ok:disabled{opacity:.6}" +
    ".anv-msg{font-size:14px;margin:0;min-height:0}.anv-msg.e{color:#C0272D}.anv-msg.s{color:#0B4D35;font-weight:600}" +
    ".anv-isca{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}" +
    ".anv-fundo{position:fixed;inset:0;background:rgba(20,36,94,.45);display:flex;align-items:center;justify-content:center;z-index:9999;padding:16px}" +
    ".anv-caixa{position:relative;background:#fff;max-width:380px;width:100%;border-radius:12px;padding:20px;border-top:5px solid #14245E;font-family:'Schibsted Grotesk',system-ui,sans-serif;color:#141414;box-shadow:0 20px 50px rgba(20,36,94,.25)}" +
    ".anv-caixa h2{font-size:18px;line-height:1.25;color:#14245E;margin:0 34px 4px 0}.anv-caixa>p{font-size:14px;line-height:1.4;color:#33384A;margin:0 0 14px}" +
    ".anv-pular{display:block;width:100%;margin-top:8px;padding:6px;border:0;background:none;color:#14245E;font:600 14px 'Schibsted Grotesk',system-ui,sans-serif;text-decoration:underline;text-underline-offset:3px;cursor:pointer}" +
    ".anv-x{position:absolute;top:10px;right:10px;width:32px;height:32px;border:0;border-radius:99px;background:#F3F5FB;color:#14245E;font-size:18px;line-height:1;cursor:pointer}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  function campos(origem) {
    return '<input class="anv-isca" type="text" name="site" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<input type="hidden" name="origem" value="' + origem + '">' +
      '<input type="text" name="nome" placeholder="Seu nome (opcional)" autocomplete="name" aria-label="Seu nome (opcional)">' +
      '<input type="email" name="email" placeholder="Seu email" required autocomplete="email" aria-label="Seu email">' +
      '<label class="anv-ck"><input type="checkbox" name="aceite" value="1" required> Aceito receber emails da Astat. Saio quando quiser.</label>' +
      '<button class="anv-ok" type="submit">Quero receber</button><p class="anv-msg" role="status"></p>';
  }
  function ligar(form, depois) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = form.querySelector(".anv-msg"), bt = form.querySelector(".anv-ok");
      bt.disabled = true; msg.className = "anv-msg"; msg.textContent = "Enviando…";
      fetch(URL, { method: "POST", body: new FormData(form) })
        .then(function (r) { return r.json().then(function (j) { return { r: r, j: j }; }); })
        .then(function (x) {
          if (x.j && x.j.ok) { msg.className = "anv-msg s"; msg.textContent = "Pronto. Você vai receber as novidades da Astat."; form.reset(); if (depois) setTimeout(depois, 900); }
          else throw x.j && x.j.erro;
        })
        .catch(function (err) {
          bt.disabled = false; msg.className = "anv-msg e";
          msg.textContent = err === "email" ? "Confira o email." : err === "espera" ? "Aguarde alguns segundos e tente de novo." : "Não deu para enviar agora. Escreva para contato@astat.com.br.";
          if (depois) setTimeout(depois, 1500);
        });
    });
  }
  function baixar(a) { var l = document.createElement("a"); l.href = a.href; if (a.hasAttribute("download")) l.setAttribute("download", a.getAttribute("download") || ""); document.body.appendChild(l); l.click(); l.remove(); }
  function abrir(a) {
    var origem = (a.getAttribute("data-novidades") || "site").replace(/[^a-z0-9\-]/gi, "");
    var f = document.createElement("div"); f.className = "anv-fundo";
    f.innerHTML = '<div class="anv-caixa" role="dialog" aria-modal="true" aria-label="Receber novidades da Astat">' +
      '<button class="anv-x" type="button" aria-label="Fechar e baixar">×</button><h2>Quer saber quando sair o próximo estudo?</h2><p>Opcional. O download começa de qualquer jeito.</p>' +
      '<form class="anv-f">' + campos(origem) + '</form><button class="anv-pular" type="button">Não, só baixar</button></div>';
    document.body.appendChild(f);
    var feito = false;
    function fim() { if (feito) return; feito = true; document.removeEventListener("keydown", k); f.remove(); baixar(a); }
    function k(e) { if (e.key === "Escape") fim(); }
    ligar(f.querySelector("form"), fim);
    f.querySelector(".anv-pular").addEventListener("click", fim);
    f.querySelector(".anv-x").addEventListener("click", fim);
    f.addEventListener("click", function (e) { if (e.target === f) fim(); });
    document.addEventListener("keydown", k);
    setTimeout(function () { var i = f.querySelector('input[name=email]'); if (i) i.focus(); }, 50);
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-novidades]");
    if (!a || e.metaKey || e.ctrlKey) return;
    e.preventDefault(); abrir(a);
  });
  function montarFixos() {
    var fs = document.querySelectorAll("form[data-novidades-form]");
    for (var i = 0; i < fs.length; i++) {
      var fm = fs[i]; if (fm.dataset.ok) continue; fm.dataset.ok = "1"; fm.classList.add("anv-f");
      fm.innerHTML = campos((fm.getAttribute("data-novidades-form") || "site").replace(/[^a-z0-9\-]/gi, "")); ligar(fm);
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", montarFixos); else montarFixos();
})();
