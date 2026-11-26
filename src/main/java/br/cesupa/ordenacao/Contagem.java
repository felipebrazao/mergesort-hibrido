package br.cesupa.ordenacao;

/** Instrumentação executada separadamente; escritas em vetor/buffer são movimentações. */
public final class Contagem {
    public long comparacoes, movimentacoes;
    public void ordenar(int[] a,int k) {
        if(k<1) throw new IllegalArgumentException("Limiar");
        comparacoes=movimentacoes=0; ordenar(a,new int[a.length],0,a.length,k);
    }
    private void ordenar(int[] a,int[] b,int lo,int hi,int k) {
        if(hi-lo<=k) {
            for(int i=lo+1;i<hi;i++) {
                int chave=a[i],j=i;
                while(j>lo) {comparacoes++; if(a[j-1]<=chave) break; a[j]=a[j-1];movimentacoes++;j--;}
                a[j]=chave;movimentacoes++;
            }
            return;
        }
        int mid=lo+(hi-lo)/2;ordenar(a,b,lo,mid,k);ordenar(a,b,mid,hi,k);
        int i=lo,j=mid,t=lo;
        while(i<mid && j<hi) {comparacoes++;b[t++]=a[i]<=a[j]?a[i++]:a[j++];movimentacoes++;}
        while(i<mid) {b[t++]=a[i++];movimentacoes++;}
        while(j<hi) {b[t++]=a[j++];movimentacoes++;}
        System.arraycopy(b,lo,a,lo,hi-lo);movimentacoes+=hi-lo;
    }
}
