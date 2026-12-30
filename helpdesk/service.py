from collections import Counter
from .db import Banco
from .models import Chamado

class HelpDesk:
    def __init__(self, banco=None):
        self.banco = banco or Banco()

    def abrir(self, titulo, **kw):
        return self.banco.salvar(Chamado(titulo=titulo, **kw))

    def dashboard(self):
        todos = self.banco.listar()
        resolvidos = [c for c in todos if c.resolvido_em]
        dentro = [c for c in resolvidos if not c.sla_vencido]
        tempos = [(c.resolvido_em - c.criado_em).total_seconds() / 3600 for c in resolvidos]
        return {
            "total": len(todos),
            "por_status": dict(Counter(c.status for c in todos)),
            "por_categoria": dict(Counter(c.categoria for c in todos)),
            "sla_cumprido_pct": round(100 * len(dentro) / len(resolvidos), 1) if resolvidos else None,
            "tempo_medio_resolucao_h": round(sum(tempos) / len(tempos), 2) if tempos else None,
            "vencidos_abertos": sum(1 for c in todos if not c.resolvido_em and c.sla_vencido),
        }
