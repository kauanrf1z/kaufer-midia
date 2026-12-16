// Implantado em 15/12/2026 no projeto Apps Script "Leads Kaufer - recebedor" (conta Google do Kauan), grava na planilha "Leads Kaufer".
function doPost(e) {
  var d = JSON.parse(e.postData.contents);
  var sh = SpreadsheetApp.openById('1pBXe4bJoa_A5_I0RTC8emnVF7W3-FnyNyZoPrOGV6R0').getSheets()[0];
  if (sh.getLastRow() === 0) {
    sh.appendRow(['Data','Nome','WhatsApp','Cidade','Renda','Faixa','Idade','Terreno','Valor terreno','Área m²','Padrão','Obra','FGTS','Parcela','Entrada','Etapa']);
  }
  sh.appendRow([new Date(), d.nome, d.fone, d.cidade, d.renda, d.faixa, d.idade, d.terreno, d.valorTerreno, d.area, d.padrao, d.obra, d.fgts, d.parcela, d.entrada, 'Novo']);
  return ContentService.createTextOutput('ok');
}
