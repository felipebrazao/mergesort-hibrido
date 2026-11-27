package br.cesupa.ordenacao;
import java.nio.file.*;
import java.io.*;
import java.util.*;
import java.util.concurrent.TimeUnit;
import org.openjdk.jmh.runner.Runner;
import org.openjdk.jmh.runner.options.*;
import org.openjdk.jmh.results.format.ResultFormatType;

public final class Experimentos {
    public static void main(String[] args) throws Exception {
        String modo=args.length==0?"piloto":args[0];
        if(modo.equals("contagens")) {contagens();return;}
        boolean piloto=modo.equals("piloto");
        boolean complementar=modo.equals("complementar-limiares");
        if(!piloto && !modo.equals("final") && !complementar) throw new IllegalArgumentException("Use piloto, final, complementar-limiares ou contagens");
        Path out=Path.of("resultados",modo);Files.createDirectories(out);
        // Mesma ordem de configurações nos forks; ordem externa sorteada por blocos no script.
        OptionsBuilder b=new OptionsBuilder();
        b.include("OrdenacaoBenchmark.ordenar").forks(piloto?1:3).warmupIterations(5)
          .measurementIterations(10).warmupTime(TimeValue.milliseconds(200))
          .measurementTime(TimeValue.milliseconds(200)).threads(1)
          .jvmArgs("-Xms1g","-Xmx1g","-XX:+UseG1GC")
          .shouldFailOnError(true).resultFormat(ResultFormatType.JSON)
          .result(out.resolve("jmh.json").toString());
        if(piloto) {b.param("n","1024","1048576").param("perfil","aleatorio").param("variante","PURO","H24").param("fase","ajuste");}
        if(complementar) {
            b.param("variante","PURO","H32","H64","H128","H256","H512");
            // OptionsBuilder acumula valores em chamadas repetidas a param.
            if(args.length<=1) b.param("n","1024","4096","16384","65536","262144","655360","1048576");
        } else if(!piloto) {
            // Preserva o conjunto da campanha principal após ampliar o @Param.
            b.param("variante","PURO","H1","H4","H8","H16","H24","H32","H48","H64");
        }
        // Filtro de bloco definido pelo script para permitir retomada e ordem aleatória.
        if(args.length>1) {b.param("perfil",args[1]).param("fase",args[2]).param("n",args[3]);b.result(out.resolve(args[1]+"-"+args[2]+"-"+args[3]+".json").toString());}
        new Runner(b.build()).run();
    }
    private static void contagens() throws IOException {
        Files.createDirectories(Path.of("resultados/final"));
        try(PrintWriter w=new PrintWriter(Files.newBufferedWriter(Path.of("resultados/final/contagens.csv")))) {
            w.println("fase,perfil,n,variante,semente,comparacoes,movimentacoes,buffer_bytes");
            for(String fase:List.of("ajuste","avaliacao")) for(String perfil:List.of("aleatorio","crescente","decrescente","quase"))
              for(int n:new int[]{1024,4096,16384,65536,262144,1048576}) for(String v:List.of("PURO","H1","H4","H8","H16","H24","H32","H48","H64","H128","H256","H512"))
                for(int s=0;s<(perfil.equals("crescente")||perfil.equals("decrescente")?1:10);s++) {
                    long seed=Instancias.semente(fase,s);int[] a=Instancias.gerar(n,perfil,seed),expected=a.clone();Arrays.sort(expected);
                    Contagem c=new Contagem();c.ordenar(a,v.equals("PURO")?1:Integer.parseInt(v.substring(1)));
                    if(!Arrays.equals(a,expected)) throw new AssertionError("Contagem incorreta");
                    w.printf(Locale.ROOT,"%s,%s,%d,%s,%d,%d,%d,%d%n",fase,perfil,n,v,seed,c.comparacoes,c.movimentacoes,4L*n);
                }
        }
    }
}
