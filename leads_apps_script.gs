// Cole este código em script.google.com (Extensões > Apps Script na planilha "Leads Kaufer").
// Depois: Implantar > Nova implantação > Tipo "App da Web" > Executar como: Eu > Quem pode acessar: Qualquer pessoa.
// Copie a URL gerada e mande para o Claude colocar no simulador (SHEETS_URL).
function doPost(e) {
  var d = JSON.parse(e.postData.contents);
  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (sh.getLastRow() === 0) {
    sh.appendRow(['Data','Nome','WhatsApp','Cidade','Renda','Faixa','Idade','Terreno','Valor terreno','Área m²','Padrão','Obra','FGTS','Parcela','Entrada','Etapa']);
  }
  sh.appendRow([new Date(), d.nome, d.fone, d.cidade, d.renda, d.faixa, d.idade, d.terreno, d.valorTerreno, d.area, d.padrao, d.obra, d.fgts, d.parcela, d.entrada, 'Novo']);
  return ContentService.createTextOutput('ok');
}
