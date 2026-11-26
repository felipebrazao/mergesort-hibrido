package br.cesupa.ordenacao;
/** Versão de observação: aplica às identidades exatamente as mesmas movimentações das chaves. */
public final class Estabilidade {
    private Estabilidade() {}
    public static int[] identidadesOrdenadas(int[] entrada,int k) {
        if(k<1) throw new IllegalArgumentException("Limiar");
        int[] a=entrada.clone(),id=new int[a.length];for(int i=0;i<id.length;i++)id[i]=i;
        ordenar(a,id,new int[a.length],new int[a.length],0,a.length,k);return id;
    }
    private static void ordenar(int[] a,int[] id,int[] b,int[] bi,int lo,int hi,int k) {
        if(hi-lo<=k) {
            for(int i=lo+1;i<hi;i++) {
                int chave=a[i],identidade=id[i],j=i;
                while(j>lo && a[j-1]>chave) {a[j]=a[j-1];id[j]=id[j-1];j--;}
                a[j]=chave;id[j]=identidade;
            }return;
        }
        int mid=lo+(hi-lo)/2;ordenar(a,id,b,bi,lo,mid,k);ordenar(a,id,b,bi,mid,hi,k);
        int i=lo,j=mid,t=lo;
        while(i<mid && j<hi) {int origem=a[i]<=a[j]?i++:j++;b[t]=a[origem];bi[t++]=id[origem];}
        while(i<mid){b[t]=a[i];bi[t++]=id[i++];}
        while(j<hi){b[t]=a[j];bi[t++]=id[j++];}
        System.arraycopy(b,lo,a,lo,hi-lo);System.arraycopy(bi,lo,id,lo,hi-lo);
    }
}
