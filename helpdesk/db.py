import sqlite3
from datetime import datetime
from .models import Chamado

SCHEMA = """
CREATE TABLE IF NOT EXISTS chamados(
 id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT, categoria TEXT, prioridade TEXT,
 solicitante TEXT, descricao TEXT, tecnico TEXT, status TEXT, solucao TEXT,
 criado_em TEXT, resolvido_em TEXT);
CREATE TABLE IF NOT EXISTS comentarios(
 id INTEGER PRIMARY KEY AUTOINCREMENT, chamado_id INTEGER, autor TEXT, texto TEXT, criado_em TEXT);
"""

class Banco:
    def __init__(self, caminho="helpdesk.db"):
        self.conn = sqlite3.connect(caminho)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)

    def salvar(self, c: Chamado):
        dados = (c.titulo, c.categoria, c.prioridade, c.solicitante, c.descricao, c.tecnico,
                 c.status, c.solucao, c.criado_em.isoformat(),
                 c.resolvido_em.isoformat() if c.resolvido_em else None)
        if c.id:
            self.conn.execute("UPDATE chamados SET titulo=?,categoria=?,prioridade=?,solicitante=?,descricao=?,tecnico=?,status=?,solucao=?,criado_em=?,resolvido_em=? WHERE id=?", dados + (c.id,))
        else:
            cur = self.conn.execute("INSERT INTO chamados VALUES(NULL,?,?,?,?,?,?,?,?,?,?)", dados)
            c.id = cur.lastrowid
        self.conn.commit()
        return c

    def listar(self, status=None):
        q, p = "SELECT * FROM chamados", []
        if status:
            q += " WHERE status=?"; p.append(status)
        return [self._row(r) for r in self.conn.execute(q + " ORDER BY criado_em", p)]

    def buscar(self, termo):
        return [self._row(r) for r in self.conn.execute(
            "SELECT * FROM chamados WHERE titulo LIKE ? OR descricao LIKE ?", (f"%{termo}%", f"%{termo}%"))]

    @staticmethod
    def _row(r):
        return Chamado(titulo=r["titulo"], categoria=r["categoria"], prioridade=r["prioridade"],
            solicitante=r["solicitante"], descricao=r["descricao"], tecnico=r["tecnico"],
            status=r["status"], solucao=r["solucao"], id=r["id"],
            criado_em=datetime.fromisoformat(r["criado_em"]),
            resolvido_em=datetime.fromisoformat(r["resolvido_em"]) if r["resolvido_em"] else None)
