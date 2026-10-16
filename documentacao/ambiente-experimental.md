# Ambiente experimental previsto — computador pessoal

Autores: Felipe Gabriel Souza Libório; Felipe Vieira Brazão e Silva; Gabriel Coelho Goes; João Ricardo Silva de Almeida.

Filiação: Centro Universitário do Estado do Pará — CESUPA.

As especificações abaixo foram transcritas da captura enviada pelo grupo; a configuração efetiva do software será registrada antes da coleta dos resultados.

| Componente | Configuração |
|---|---|
| Plataforma | Computador pessoal, execução local |
| Processador | AMD Ryzen 5 7520U with Radeon Graphics |
| Frequência informada na captura | 2,80 GHz; não pressupõe frequência fixa durante os testes |
| Memória instalada | 8,00 GB, com 7,28 GB utilizáveis conforme a captura |
| Arquitetura | Processador x64 e sistema operacional de 64 bits |
| Sistema operacional | Windows 11 Home Single Language, versão 25H2, compilação 26200.9457, 64 bits |
| Linguagem prevista | Java 21 |
| JDK/JVM | Distribuição e versão exata a registrar após a instalação |
| Medição prevista | JMH; versão exata registrada no projeto |
| Execução dos algoritmos | Sequencial, com uma thread de benchmark |
| Heap previsto da JVM | Inicial e máximo de 1 GiB: -Xms1g -Xmx1g, a validar no piloto |

O modelo e o tipo do armazenamento não aparecem na captura. As entradas serão processadas em memória, com geração, cópia e gravação dos resultados fora do intervalo cronometrado. A placa gráfica não será utilizada na ordenação sequencial em Java. Os identificadores do dispositivo e do produto não são necessários para a descrição científica do ambiente.

## Texto para a metodologia do artigo parcial

Os algoritmos serão implementados em Java 21 e avaliados localmente no computador pessoal de um dos integrantes, equipado com processador AMD Ryzen 5 7520U, frequência informada de 2,80 GHz, 8 GB de memória RAM instalada e arquitetura x64. O computador utiliza Windows 11 Home Single Language de 64 bits, versão 25H2, compilação 26200.9457, conforme captura fornecida pelo grupo. A configuração do sistema será reconfirmada antes dos experimentos, juntamente com a distribuição e a versão exata do JDK. Os algoritmos serão executados sequencialmente, com uma thread de benchmark, e as medições serão organizadas com JMH, incluindo aquecimento da JVM antes da coleta. Prevê-se heap inicial e máximo de 1 GiB, sujeito à validação em uma execução piloto. A geração e a cópia das entradas, assim como a gravação dos resultados, ocorrerão fora do intervalo de medição da ordenação. Serão utilizados pelo menos cinco tamanhos crescentes de entrada e dez repetições medidas por configuração. Todas as variantes serão avaliadas na mesma máquina, ligada à tomada e sob o mesmo modo de energia, com redução de atividades concorrentes e registro dos parâmetros de execução e da dispersão dos tempos.

## Cuidados previstos na comparação

- Executar todas as variantes no mesmo computador, ligado à tomada e sob o mesmo modo de energia.
- Fechar aplicações desnecessárias e evitar atualizações, downloads e outras tarefas pesadas durante as medições.
- Registrar o modo de energia usado e manter condições de ventilação semelhantes entre as sessões.
- Preparar uma cópia nova da entrada não ordenada para cada ordenação; impedir que as repetições reutilizem um vetor já ordenado.
- Usar as mesmas instâncias de entrada para comparar limiares e variantes, com sementes registradas.
- Incluir aquecimento e registrar separadamente as repetições medidas. Fixar os parâmetros finais do JMH após um piloto.
- Contar comparações e movimentações em execuções separadas das medições principais de tempo.
- Validar ordenação e preservação dos elementos fora da região cronometrada.
- Apresentar a dispersão dos tempos e discutir possíveis efeitos de atividades concorrentes e variações de frequência e temperatura.

## Dados ainda a registrar na execução

- Confirmar se a versão e a compilação do Windows permanecem as mesmas na data dos experimentos.
- Distribuição e versão exata do JDK/JVM, versão do JMH e parâmetros de execução.
- Modo de energia, tamanhos de entrada, sementes e número de repetições.
- Modelo do armazenamento, caso seja necessário documentar o equipamento de forma mais completa.

Fonte das especificações de hardware: captura das informações do dispositivo fornecida pelo grupo. A ferramenta prevista de medição está documentada no [projeto JMH do OpenJDK](https://github.com/openjdk/jmh). Essas informações de ambiente não substituem as dez referências científicas da matriz.
