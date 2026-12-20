/* Astat · janela opcional de novidades antes do download.
   Uso: em qualquer link de download, acrescente data-novidades, por exemplo
   <a href="/estudos/indice-001.pdf" data-novidades="indice-001" download>Baixar o estudo</a>
   e carregue no fim da página:
   <script src="https://tally.so/widgets/embed.js"></script>
   <script src="/js/astat-novidades.js" defer></script>
   O formulário do Tally (FORM_ID) tem: nome (opcional), email, caixa "quero receber novidades" e o campo oculto "origem". */
(function () {
  var FORM_ID = "aOxVdy"; // formulário "Novidades da Astat" no Tally
  var css = ".anv-fundo{position:fixed;inset:0;background:rgba(20,36,94,.45);display:flex;align-items:center;justify-content:center;z-index:9999;padding:16px}" +
    ".anv-caixa{position:relative;background:#fff;max-width:380px;width:100%;border-radius:12px;padding:20px 20px 14px;border-top:5px solid #14245E;font-family:'Schibsted Grotesk',system-ui,sans-serif;color:#141414;box-shadow:0 20px 50px rgba(20,36,94,.25)}" +
    ".anv-caixa h2{font-size:18px;line-height:1.25;letter-spacing:-.01em;color:#14245E;margin:0 28px 4px 0}.anv-caixa p{font-size:14px;line-height:1.4;color:#33384A;margin:0 0 4px}" +
    ".anv-caixa iframe{display:block;width:calc(100% + 4px);margin-left:-2px;border:0;height:215px}" +
    ".anv-pular{display:block;width:100%;margin-top:2px;padding:6px;border:0;background:none;color:#14245E;font:600 14px 'Schibsted Grotesk',system-ui,sans-serif;text-decoration:underline;text-underline-offset:3px;cursor:pointer}" +
    ".anv-x{position:absolute;top:10px;right:10px;width:32px;height:32px;border:0;border-radius:99px;background:#F3F5FB;color:#14245E;font-size:18px;line-height:1;cursor:pointer}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  function baixar(a) { var l = document.createElement("a"); l.href = a.href; if (a.hasAttribute("download")) l.setAttribute("download", a.getAttribute("download") || ""); document.body.appendChild(l); l.click(); l.remove(); }
  function abrir(a) {
    var origem = a.getAttribute("data-novidades") || "site";
    var f = document.createElement("div"); f.className = "anv-fundo";
    f.innerHTML = '<div class="anv-caixa" role="dialog" aria-modal="true" aria-label="Receber novidades da Astat">' +
      '<button class="anv-x" type="button" aria-label="Fechar e baixar">×</button><h2>Quer saber quando sair o próximo estudo?</h2><p>Opcional. O download começa de qualquer jeito.</p>' +
      '<iframe title="Novidades da Astat" src="https://tally.so/embed/' + FORM_ID + '?hideTitle=1&transparentBackground=1&alignLeft=1&origem=' + encodeURIComponent(origem) + '"></iframe>' +
      '<button class="anv-pular" type="button">Não, só baixar</button></div>';
    document.body.appendChild(f);
    var feito = false;
    function fim() { if (feito) return; feito = true; window.removeEventListener("message", ouvir); f.remove(); baixar(a); }
    function ouvir(e) { if (typeof e.data === "string" && e.data.indexOf("Tally.FormSubmitted") > -1) fim(); }
    window.addEventListener("message", ouvir);
    f.querySelector(".anv-pular").addEventListener("click", fim); f.querySelector(".anv-x").addEventListener("click", fim);
    f.addEventListener("click", function (e) { if (e.target === f) fim(); });
    document.addEventListener("keydown", function k(e) { if (e.key === "Escape") { document.removeEventListener("keydown", k); fim(); } });
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-novidades]");
    if (!a || e.metaKey || e.ctrlKey) return;
    e.preventDefault(); abrir(a);
  });
})();
