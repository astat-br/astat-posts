/* Astat · janela opcional de novidades antes do download.
   Uso: em qualquer link de download, acrescente data-novidades, por exemplo
   <a href="/estudos/indice-001.pdf" data-novidades="indice-001" download>Baixar o estudo</a>
   e carregue no fim da página:
   <script src="https://tally.so/widgets/embed.js"></script>
   <script src="/js/astat-novidades.js" defer></script>
   O formulário do Tally (FORM_ID) tem: nome (opcional), email, caixa "quero receber novidades" e o campo oculto "origem". */
(function () {
  var FORM_ID = "FORM_ID"; // trocar pelo código do formulário "Novidades da Astat" no Tally
  var css = ".anv-fundo{position:fixed;inset:0;background:rgba(20,36,94,.55);display:flex;align-items:center;justify-content:center;z-index:9999;padding:16px}" +
    ".anv-caixa{background:#fff;max-width:460px;width:100%;border-radius:14px;padding:22px 22px 16px;font-family:'Schibsted Grotesk',system-ui,sans-serif;color:#141414}" +
    ".anv-caixa h2{font-size:22px;letter-spacing:-.02em;margin:0 0 6px}.anv-caixa p{font-size:15px;color:#33384A;margin:0 0 10px}" +
    ".anv-caixa iframe{width:100%;border:0;min-height:300px}.anv-pular{display:block;width:100%;margin-top:8px;padding:12px;border:2px solid #14245E;border-radius:10px;background:#fff;color:#14245E;font:700 15px 'Space Mono',monospace;cursor:pointer}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  function baixar(a) { var l = document.createElement("a"); l.href = a.href; if (a.hasAttribute("download")) l.setAttribute("download", a.getAttribute("download") || ""); document.body.appendChild(l); l.click(); l.remove(); }
  function abrir(a) {
    var origem = a.getAttribute("data-novidades") || "site";
    var f = document.createElement("div"); f.className = "anv-fundo";
    f.innerHTML = '<div class="anv-caixa" role="dialog" aria-modal="true" aria-label="Receber novidades da Astat">' +
      '<h2>Quer receber os próximos estudos?</h2><p>Deixe seu email, se quiser. O download começa de qualquer jeito.</p>' +
      '<iframe title="Novidades da Astat" src="https://tally.so/embed/' + FORM_ID + '?hideTitle=1&transparentBackground=1&dynamicHeight=1&origem=' + encodeURIComponent(origem) + '"></iframe>' +
      '<button class="anv-pular" type="button">Não, obrigado. Só baixar</button></div>';
    document.body.appendChild(f);
    var feito = false;
    function fim() { if (feito) return; feito = true; window.removeEventListener("message", ouvir); f.remove(); baixar(a); }
    function ouvir(e) { if (typeof e.data === "string" && e.data.indexOf("Tally.FormSubmitted") > -1) fim(); }
    window.addEventListener("message", ouvir);
    f.querySelector(".anv-pular").addEventListener("click", fim);
    f.addEventListener("click", function (e) { if (e.target === f) fim(); });
    document.addEventListener("keydown", function k(e) { if (e.key === "Escape") { document.removeEventListener("keydown", k); fim(); } });
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-novidades]");
    if (!a || e.metaKey || e.ctrlKey) return;
    e.preventDefault(); abrir(a);
  });
})();
