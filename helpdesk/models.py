from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

SLA_HORAS = {"critica": 4, "alta": 8, "media": 24, "baixa": 72}
CATEGORIAS = {"hardware", "software", "rede", "acesso", "microsoft365", "outros"}
STATUS = ["aberto", "em_atendimento", "aguardando_usuario", "resolvido", "fechado"]

def agora():
    return datetime.now(timezone.utc)

@dataclass
class Chamado:
    titulo: str
    categoria: str = "outros"
    prioridade: str = "media"
    solicitante: str = ""
    descricao: str = ""
    tecnico: str = ""
    status: str = "aberto"
    solucao: str = ""
    id: int | None = None
    criado_em: datetime = field(default_factory=agora)
    resolvido_em: datetime | None = None

    def __post_init__(self):
        if self.categoria not in CATEGORIAS:
            raise ValueError(f"Categoria inválida: {self.categoria}")
        if self.prioridade not in SLA_HORAS:
            raise ValueError(f"Prioridade inválida: {self.prioridade}")

    @property
    def prazo_sla(self):
        return self.criado_em + timedelta(hours=SLA_HORAS[self.prioridade])

    @property
    def sla_vencido(self):
        fim = self.resolvido_em or agora()
        return fim > self.prazo_sla

    def avancar(self, novo_status, solucao=""):
        if novo_status not in STATUS:
            raise ValueError(f"Status inválido: {novo_status}")
        if STATUS.index(novo_status) < STATUS.index(self.status):
            raise ValueError("Não é possível voltar o status do chamado")
        self.status = novo_status
        if solucao:
            self.solucao = solucao
        if novo_status in ("resolvido", "fechado") and not self.resolvido_em:
            self.resolvido_em = agora()
