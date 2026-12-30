# HelpDesk TI — Sistema de Chamados de Suporte

Sistema de **help desk / service desk** para suporte de TI N1/N2, feito em **Python + SQLite** (sem dependências externas), por Pedro Ricarte — formado em Gestão da Tecnologia da Informação (GTI) e estudante de Biomedicina.

## Funcionalidades
- Abertura de chamados com categoria (hardware, software, rede, acesso, Microsoft 365), prioridade e solicitante
- **SLA automático por prioridade** (crítica 4h, alta 8h, média 24h, baixa 72h) com alerta de vencimento
- Fluxo de status: aberto → em atendimento → aguardando usuário → resolvido → fechado
- Atribuição de técnico, registro de solução e histórico de comentários
- **Dashboard** com métricas: chamados por status/categoria, SLA cumprido (%), tempo médio de resolução
- Busca e filtros, exportação CSV
- Testes automatizados (`python -m unittest`)

## Como rodar
```bash
python app.py demo     # cria base com chamados de exemplo e mostra o dashboard
python app.py novo "PC não liga" --categoria hardware --prioridade alta --solicitante "Maria"
python app.py listar --status aberto
python app.py dashboard
python -m unittest discover tests
```

## Arquitetura
- `helpdesk/models.py` — entidades e regras de SLA/status
- `helpdesk/db.py` — persistência SQLite
- `helpdesk/service.py` — regras de negócio e métricas
- `app.py` — CLI

## Versão mobile (PWA)
Abra `web/index.html` no celular ou sirva a pasta `web/` — funciona offline, salva os chamados no aparelho e pode ser instalada na tela inicial ("Adicionar à tela inicial").

## CRM completo
A versão web evoluiu para **CRM + HelpDesk**: dashboard com KPIs e funil de vendas, clientes, pipeline Kanban (arrastar no PC / avançar no celular), tarefas/follow-ups e chamados com SLA. Responsivo, instalável como PWA e com dados salvos no aparelho.
