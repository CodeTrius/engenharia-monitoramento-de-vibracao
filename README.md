# Vibração em rolamentos

Em quais trechos a amplitude de vibração ultrapassa a referência do rolamento normal?

[Abrir painel](https://codetrius.github.io/engenharia-monitoramento-de-vibracao/)

## Dados e método

O estudo usa o canal do acelerômetro do lado de acionamento (DE), com carga nominal de 0 hp. O arquivo 97 é o ensaio normal; 105 e 118 são os ensaios de 12 kHz com defeitos induzidos de 0,007 polegada na pista interna e na esfera. São aquisições independentes. A posição é indicada pelo índice da amostra de cada arquivo. Não há extrapolação para a vida útil do rolamento.

Cada janela completa contém 2.048 amostras sem sobreposição. Subtraímos a média da janela e calculamos a raiz da média dos quadrados (RMS), na escala original do sinal. A primeira metade das janelas normais define os percentis 95 e 99. O teste do ensaio normal usa a segunda metade, que ficou fora da calibração. Um alerta indica RMS estritamente acima do limiar.

**Resultado.** No percentil 99, três das 60 janelas normais de teste ficaram acima do limiar. Nos ensaios de pista interna e de esfera, foram 59 de 59 em cada arquivo. Isso descreve estes ensaios; um alerta isolado não diagnostica o tipo de falha de uma máquina.

## Reprodução

~~~sh
python -m pip install scipy numpy
python preparar.py caminho/para/arquivos-mat
python -m http.server 8000 --directory docs
~~~

Abra http://localhost:8000 no navegador.

## Fontes

[Bearing Data Center, Case Western Reserve University](https://engineering.case.edu/bearingdatacenter/download-data-file). Baixe os arquivos [97.mat](https://engineering.case.edu/sites/default/files/97.mat), [105.mat](https://engineering.case.edu/sites/default/files/105.mat) e [118.mat](https://engineering.case.edu/sites/default/files/118.mat) para uma mesma pasta.
