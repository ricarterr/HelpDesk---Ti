import unittest
from datetime import timedelta
from helpdesk.db import Banco
from helpdesk.service import HelpDesk
from helpdesk.models import Chamado, agora

class TestHelpDesk(unittest.TestCase):
    def setUp(self):
        self.hd = HelpDesk(Banco(":memory:"))

    def test_sla_por_prioridade(self):
        c = Chamado("x", prioridade="critica")
        self.assertEqual(c.prazo_sla - c.criado_em, timedelta(hours=4))

    def test_fluxo_status(self):
        c = self.hd.abrir("PC lento", categoria="hardware")
        c.avancar("em_atendimento"); c.avancar("resolvido", "Limpeza e SSD")
        self.assertIsNotNone(c.resolvido_em)
        with self.assertRaises(ValueError):
            c.avancar("aberto")

    def test_dashboard(self):
        c = self.hd.abrir("Sem rede", categoria="rede", prioridade="alta")
        c.avancar("resolvido"); self.hd.banco.salvar(c)
        d = self.hd.dashboard()
        self.assertEqual(d["total"], 1)
        self.assertEqual(d["sla_cumprido_pct"], 100.0)

    def test_categoria_invalida(self):
        with self.assertRaises(ValueError):
            Chamado("x", categoria="banana")

if __name__ == "__main__":
    unittest.main()
