# Verificação independente das contagens

Para n potência de dois e os limiares testados, seja m a maior potência de dois menor ou igual a k e L=log2(n/m). As folhas têm exatamente m elementos; em cada nível de intercalação são feitas 2n escritas (n no buffer, n na cópia de volta).

Em entrada crescente:

- comparações: n − n/m + (n/2)L;
- escritas: n − n/m + 2nL.

Em entrada decrescente:

- comparações: n(m−1)/2 + (n/2)L;
- escritas: n(m−1)/2 + n − n/m + 2nL.

As fórmulas da inserção somam, por folha, as comparações e escritas de cada posição: na crescente, m−1 comparações e m−1 escritas da chave; na decrescente, m(m−1)/2 comparações e deslocamentos, além das m−1 escritas de chave. Na intercalação, as metades desses dois perfis ficam em intervalos disjuntos de chaves, exigindo metade do comprimento em comparações por chamada.

Para k=1, em qualquer permutação e n potência de dois, as escritas são exatamente 2n log2 n. As comparações ficam entre (n/2)log2 n e n log2 n − n + 1.

O analisador confere essas identidades e limites contra os dados brutos. O tamanho 655360 é excluído dessa checagem específica porque pode gerar folhas de comprimentos não potência de dois; permanece validado contra a referência ordenada. Esse teste é independente da reprodução do algoritmo instrumentado e não usa tempos experimentais para definir resultados esperados.
