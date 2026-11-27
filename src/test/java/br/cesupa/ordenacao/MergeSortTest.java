package br.cesupa.ordenacao;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import java.util.*;

class MergeSortTest {
    private static final int[] KS={1,4,8,16,24,32,48,64,128,256,512};
    private void conferir(int[] original) {
        int[] esperado=original.clone();Arrays.sort(esperado);
        for(int k:KS) {
            int[] a=original.clone();MergeSort.ordenar(a,new int[a.length],k);assertArrayEquals(esperado,a,"k="+k);
            int[] b=original.clone();new Contagem().ordenar(b,k);assertArrayEquals(a,b,"instrumentação k="+k);
        }
    }
    @Test void casosLimites() {
        for(int[] a:new int[][]{{},{1},{2,1},{1,1,1},{Integer.MAX_VALUE,0,Integer.MIN_VALUE,-1,Integer.MAX_VALUE}}) conferir(a);
    }
    @Test void exaustivoComRepetidos() {
        for(int n=0;n<=8;n++) {int total=(int)Math.pow(3,n);for(int code=0;code<total;code++) {
            int[] a=new int[n];int c=code;for(int i=0;i<n;i++){a[i]=c%3-1;c/=3;}conferir(a);
        }}
    }
    @Test void tamanhosPerfisESementes() {
        for(int n:new int[]{3,31,32,33,63,64,65,1024,4096}) for(String p:List.of("aleatorio","crescente","decrescente","quase"))
            for(int s=0;s<10;s++) conferir(Instancias.gerar(n,p,Instancias.semente("avaliacao",s)));
    }
    @Test void contratos() {
        assertThrows(IllegalArgumentException.class,()->MergeSort.ordenar(new int[2],new int[2],0));
        assertThrows(IllegalArgumentException.class,()->MergeSort.ordenar(new int[2],new int[1],1));
        int[] a={1};assertThrows(IllegalArgumentException.class,()->MergeSort.ordenar(a,a,1));
    }
    @Test void reproducaoEGerador() {
        for(String p:List.of("aleatorio","crescente","decrescente","quase")) {
            int[] a=Instancias.gerar(1000,p,123);assertArrayEquals(a,Instancias.gerar(1000,p,123));
            Arrays.sort(a);for(int i=0;i<a.length;i++) assertEquals(i,a[i]);
        }
        for(int i=0;i<10;i++) for(int j=0;j<10;j++) assertNotEquals(Instancias.semente("ajuste",i),Instancias.semente("avaliacao",j));
    }
    @Test void contagensConhecidas() {
        Contagem c=new Contagem();c.ordenar(new int[]{3,2,1},3);assertEquals(3,c.comparacoes);assertEquals(5,c.movimentacoes);
        c.ordenar(new int[]{1,2,3},3);assertEquals(2,c.comparacoes);assertEquals(2,c.movimentacoes);
        c.ordenar(new int[]{2,1},1);assertEquals(1,c.comparacoes);assertEquals(4,c.movimentacoes);
    }
    @Test void estabilidadeComIdentidades() {
        Random r=new Random(2711);
        for(int n:new int[]{0,1,2,17,33,65,1000}) for(int repeticao=0;repeticao<20;repeticao++) {
            int[] a=new int[n];for(int i=0;i<n;i++)a[i]=r.nextInt(7)-3;
            Integer[] esperado=new Integer[n];for(int i=0;i<n;i++)esperado[i]=i;
            Arrays.sort(esperado,Comparator.comparingInt(i->a[i]));
            for(int k:KS) {
                int[] ids=Estabilidade.identidadesOrdenadas(a,k);
                for(int i=0;i<n;i++)assertEquals(esperado[i].intValue(),ids[i]);
            }
        }
    }
}
