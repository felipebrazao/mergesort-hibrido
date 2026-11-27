# Extensão da faixa de limiares — 27/11/2026

Campanha adicional independente. `resultados/final` e `resultados/analise` são preservados byte a byte. Os dados, contagens, metadados, tabelas e figuras desta campanha ficam exclusivamente em `resultados/complementar-limiares/`.

## Pergunta e desenho previamente definidos

Investigar se a faixa ampliada revela um mínimo interno de tempo observado. Uma vitória no limite anterior não demonstra que exista um ótimo superior a ele. A campanha mede PURO, H32, H64, H128, H256 e H512, em ajuste e avaliação; quatro perfis; sete tamanhos: 1024, 4096, 16384, 65536, 262144, 655360 e 1048576. As mesmas sementes da campanha principal são mantidas: 10001–10010 e 20001–20010. São 336 configurações, 1008 processos JVM e 10080 iterações medidas. PURO e H64 são remedidos como referências; somente razões internas à campanha serão comparadas.

Java 21, JMH 1.37, três forks, cinco aquecimentos, dez medidas por fork, duração solicitada de 200 ms para aquecimento e medida, uma thread, G1, `-Xms1g -Xmx1g`. Execução no mesmo Ryzen 5 7520U, Windows 11, modo Equilibrado, alimentação externa confirmada pela API do Windows. A suspensão é impedida durante a coleta. A alimentação e o modo de energia são conferidos antes e depois de cada bloco. O computador deve permanecer com uso reduzido. Temperatura e frequência efetiva não são instrumentadas.

Os 56 blocos de perfil/fase/tamanho são embaralhados por Fisher–Yates com `System.Random(27112026)` antes de medir; a ordem é publicada. A ordem interna é a do JMH. O JAR não será recompilado durante a coleta. Ambiente, commit e hashes do JAR e dos fontes identificam a versão executada. Blocos incompletos são preservados e exigem arquivamento explícito; não há exclusão de tempos conforme conveniência.

Na verificação inicial foi detectado que chamadas repetidas a `OptionsBuilder.param` acumulavam tamanhos. Essa execução foi interrompida antes de aceitar qualquer bloco e seus registros foram preservados em `preparacao-interrompida/`. O filtro foi corrigido, `mvn clean verify` passou novamente com sete testes e a coleta válida foi iniciada com o novo commit e JAR registrados em `ambiente.json`. Os registros da preparação não entram na análise; essa decisão decorre de configuração incorreta, não de seus tempos.

## Contagens e análise

As seis variantes são contadas separadamente da medição de tempo, cobrindo as três novas e as referências comuns. Dez sementes para aleatório/quase ordenado e uma para cada perfil determinístico, por fase: 1848 linhas. A ordenação é verificada contra `Arrays.sort`.

A estatística de cada configuração é a mediana das três médias de dez iterações por processo. A escolha de k ocorre somente no ajuste, com menor k em empate exato; publica-se seu speedup na avaliação, calculado como tempo PURO dividido pelo tempo híbrido da mesma campanha. Tabelas incluem todas as variantes, médias por processo e dispersão. A figura principal mostra speedup contra k em n=1048576, sem combinar tempos absolutos das duas campanhas.

O analisador confere as contagens crescentes e decrescentes por fórmulas recursivas independentes da instrumentação e compara as 924 instâncias de PURO/H32/H64 com as contagens publicadas anteriormente. Essa comparação trata exclusivamente de operações, não de tempos absolutos. A campanha concluída passou nessas verificações e preservou os 131 arquivos das duas pastas da campanha principal.

Um mínimo interno é apenas o menor valor observado entre os candidatos e deve ser contextualizado pela dispersão. Se H32 vencer, a borda inferior desta campanha não foi delimitada; se H512 vencer, a borda superior continua aberta. No crescente, a inserção é linear por folha e cortes maiores podem continuar vantajosos; não se pressupõe um ótimo interno nem que esta campanha necessariamente o encontre. Não se alega significância estatística ou ótimo universal.

## Reprodução

Após preparar Java e executar `mvn clean verify`, rodar `scripts/executar-limiares.ps1`. O script não chama os modos antigos `final` ou `contagens` do executável e não chama `scripts/preparar-artigo.py`. A análise separada será executada com `python scripts/analisar-limiares.py`. Para repetir do zero, arquivar a pasta complementar inteira antes de iniciar. A retomada exige o mesmo commit e JAR.
