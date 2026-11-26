// Uso: jshell --class-path target/benchmarks.jar scripts/gerar-instancia.jsh
// Parâmetros por propriedades: -R-Dn=1024 -R-Dperfil=aleatorio -R-Dsemente=10001
import br.cesupa.ordenacao.Instancias;
import java.nio.file.*;
int n=Integer.parseInt(System.getProperty("n","1024"));
String perfil=System.getProperty("perfil","aleatorio");
long semente=Long.parseLong(System.getProperty("semente","10001"));
int[] a=Instancias.gerar(n,perfil,semente);
StringBuilder csv=new StringBuilder("indice,valor\n");
for(int i=0;i<a.length;i++)csv.append(i).append(',').append(a[i]).append('\n');
Files.createDirectories(Path.of("resultados/instancias"));
Files.writeString(Path.of("resultados/instancias/"+perfil+"-"+n+"-"+semente+".csv"),csv);
/exit
