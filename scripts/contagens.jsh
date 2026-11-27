// Contagens completas, incluindo o tamanho complementar. Executar fora da coleta de tempo.
import br.cesupa.ordenacao.*;
import java.nio.file.*;
import java.io.*;
import java.util.*;
Path saida=Path.of(System.getProperty("saida","resultados/final"));
List<String> variantes=Arrays.asList(System.getProperty("variantes","PURO,H1,H4,H8,H16,H24,H32,H48,H64,H128,H256,H512").split(","));
Files.createDirectories(saida);
PrintWriter w=new PrintWriter(Files.newBufferedWriter(saida.resolve("contagens.csv")));
w.println("fase,perfil,n,variante,semente,comparacoes,movimentacoes,buffer_bytes");
for(String fase:List.of("ajuste","avaliacao")) for(String perfil:List.of("aleatorio","crescente","decrescente","quase")) for(int n:new int[]{1024,4096,16384,65536,262144,655360,1048576}) for(String v:variantes) for(int s=0;s<(perfil.equals("crescente")||perfil.equals("decrescente")?1:10);s++) {long seed=Instancias.semente(fase,s);int[] a=Instancias.gerar(n,perfil,seed),expected=a.clone();Arrays.sort(expected);Contagem c=new Contagem();c.ordenar(a,v.equals("PURO")?1:Integer.parseInt(v.substring(1)));if(!Arrays.equals(a,expected))throw new AssertionError("Ordenação incorreta");w.printf(Locale.ROOT,"%s,%s,%d,%s,%d,%d,%d,%d%n",fase,perfil,n,v,seed,c.comparacoes,c.movimentacoes,4L*n);}
w.close();
System.out.println("Contagens concluídas e validadas.");
/exit
