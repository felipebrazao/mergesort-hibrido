# Snapshots da campanha principal

`preservacao-principal.json` foi capturado dos 131 arquivos locais antes da campanha complementar e comprova sua preservação byte a byte no notebook.

`preservacao-principal-git.json` identifica os mesmos 131 arquivos na revisão recebida pelo pull (`6497fdb`), usando os bytes canônicos do Git. Em 16 arquivos, CRLF local é convertido para LF no Git conforme `.gitattributes`; a equivalência foi conferida permitindo somente essa conversão. Dados e valores permanecem iguais. Nenhum arquivo de `resultados/final` ou `resultados/analise` foi modificado para produzir os manifests.

O validador aceita a correspondência integral ao snapshot local ou ao publicado. Isso permite validar tanto o notebook original quanto um download ZIP/checkout com LF. Uma campanha nova cria seu próprio snapshot dos arquivos existentes antes de medir.
