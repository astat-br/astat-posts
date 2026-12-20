# Captação opcional de email no site

1. Estudo (astat.com.br): o link de download do PDF ganha `data-novidades="<nome do estudo>"`. Ao clicar, abre uma janela com o formulário do Tally (nome opcional, email, aceite) e o botão "Não, obrigado. Só baixar". Enviando ou pulando, o download começa.
2. Base (dados.astat.com.br): um campo "Receba aviso de novos indicadores", com o mesmo formulário embutido na página (origem=base), sem travar nenhum download.
3. Os dois usam um único formulário do Tally, "Novidades da Astat", com o campo oculto `origem`. As respostas vão para a planilha ligada ao Tally.
4. Trocar FORM_ID no astat-novidades.js pelo código do formulário depois de criado.
