package br.cesupa.ordenacao;
import java.util.Random;

public final class Instancias {
    private Instancias() {}
    public static long semente(String fase,int indice) {
        if (indice<0 || indice>=10) throw new IllegalArgumentException("Índice de semente");
        return switch(fase) {case "ajuste" -> 10001L+indice; case "avaliacao" -> 20001L+indice; default -> throw new IllegalArgumentException("Fase");};
    }
    public static int[] gerar(int n,String perfil,long semente) {
        if(n<0) throw new IllegalArgumentException("Tamanho negativo");
        int[] a=new int[n]; for(int i=0;i<n;i++) a[i]=i;
        Random r=new Random(semente);
        switch(perfil) {
            case "aleatorio" -> {for(int i=n-1;i>0;i--) trocar(a,i,r.nextInt(i+1));}
            case "crescente" -> {}
            case "decrescente" -> {for(int i=0;i<n;i++) a[i]=n-1-i;}
            case "quase" -> {if(n>0) for(int i=0;i<(n+99)/100;i++) trocar(a,r.nextInt(n),r.nextInt(n));}
            default -> throw new IllegalArgumentException("Perfil desconhecido");
        }
        return a;
    }
    private static void trocar(int[] a,int i,int j) {int t=a[i];a[i]=a[j];a[j]=t;}
}
