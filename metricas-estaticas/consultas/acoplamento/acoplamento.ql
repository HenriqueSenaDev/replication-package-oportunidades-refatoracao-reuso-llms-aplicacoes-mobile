import java
import semmle.code.java.Dependency

predicate gerado(RefType tipo) {
  tipo.isCompilerGenerated() or
  tipo.getFile().getAbsolutePath().matches("%/build/%") or
  tipo.getFile().getAbsolutePath().matches("%/.gradle/%")
}

from RefType tipo
where
  tipo.fromSource() and
  not gerado(tipo)
select
  tipo.getFile().getAbsolutePath() as arquivo,
  tipo.getQualifiedName() as nome_tipo,
  tipo.getLocation().getStartLine() as linha,
  count(RefType destino | depends(tipo, destino) and not gerado(destino) | destino) as acoplamento_total,
  count(RefType destino | depends(tipo, destino) and destino.fromSource() and not gerado(destino) | destino) as acoplamento_codigo_fonte
