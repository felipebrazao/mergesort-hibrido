package br.cesupa.ordenacao;

/** Merge Sort binário estável, sem atalhos para trechos já ordenados. */
public final class MergeSort {
    private MergeSort() {}
    public static void ordenar(int[] a, int[] buffer, int k) {
        if (k < 1 || buffer.length < a.length || buffer == a)
            throw new IllegalArgumentException("Limiar positivo e buffer distinto com tamanho suficiente são necessários");
        ordenar(a, buffer, 0, a.length, k);
    }
    private static void ordenar(int[] a, int[] b, int lo, int hi, int k) {
        if (hi-lo <= k) {
            for (int i=lo+1;i<hi;i++) {
                int chave=a[i],j=i;
                while(j>lo && a[j-1]>chave) { a[j]=a[j-1]; j--; }
                a[j]=chave;
            }
            return;
        }
        int mid=lo+(hi-lo)/2;
        ordenar(a,b,lo,mid,k); ordenar(a,b,mid,hi,k);
        int i=lo,j=mid,t=lo;
        while(i<mid && j<hi) b[t++]=a[i]<=a[j]?a[i++]:a[j++];
        while(i<mid) b[t++]=a[i++];
        while(j<hi) b[t++]=a[j++];
        System.arraycopy(b,lo,a,lo,hi-lo);
    }
}
