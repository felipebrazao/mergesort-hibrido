package br.cesupa.ordenacao;
import java.util.Arrays;
import java.util.concurrent.TimeUnit;
import org.openjdk.jmh.annotations.*;
import org.openjdk.jmh.infra.IterationParams;
import org.openjdk.jmh.runner.IterationType;

@BenchmarkMode(Mode.AverageTime) @OutputTimeUnit(TimeUnit.MICROSECONDS)
@State(Scope.Thread) @Threads(1)
public class OrdenacaoBenchmark {
    @Param({"1024","4096","16384","65536","262144","1048576"}) public int n;
    @Param({"aleatorio","crescente","decrescente","quase"}) public String perfil;
    @Param({"PURO","H1","H4","H8","H16","H24","H32","H48","H64","H128","H256","H512"}) public String variante;
    @Param({"ajuste","avaliacao"}) public String fase;
    private int[][] bases, esperados;
    private int[] entrada,buffer,base,esperado;
    private int medida,aquecimento,k;
    @Setup(Level.Trial) public void preparar() {
        k=variante.equals("PURO")?1:Integer.parseInt(variante.substring(1));
        bases=new int[10][];esperados=new int[10][];
        for(int s=0;s<10;s++) {bases[s]=Instancias.gerar(n,perfil,Instancias.semente(fase,s));esperados[s]=bases[s].clone();Arrays.sort(esperados[s]);}
        entrada=new int[n];buffer=new int[n];medida=aquecimento=0;
    }
    @Setup(Level.Iteration) public void escolher(IterationParams p) {
        int indice=p.getType()==IterationType.MEASUREMENT?medida++%10:aquecimento++%10;
        base=bases[indice];esperado=esperados[indice];
    }
    @Setup(Level.Invocation) public void restaurar() {System.arraycopy(base,0,entrada,0,n);}
    @Benchmark public int[] ordenar() {MergeSort.ordenar(entrada,buffer,k);return entrada;}
    @TearDown(Level.Iteration) public void validar() {
        if(!Arrays.equals(entrada,esperado)) throw new AssertionError("Ordenação incorreta");
    }
}
