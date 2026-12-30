import argparse, json
from helpdesk.service import HelpDesk
from helpdesk.db import Banco

def main():
    p = argparse.ArgumentParser(description="HelpDesk TI")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("demo"); sub.add_parser("dashboard")
    n = sub.add_parser("novo"); n.add_argument("titulo")
    n.add_argument("--categoria", default="outros"); n.add_argument("--prioridade", default="media")
    n.add_argument("--solicitante", default="")
    l = sub.add_parser("listar"); l.add_argument("--status")
    a = p.parse_args()
    hd = HelpDesk(Banco(":memory:") if a.cmd == "demo" else Banco())
    if a.cmd == "demo":
        for t, cat, pri in [("Notebook não liga","hardware","alta"),("Sem acesso ao Teams","microsoft365","media"),
                            ("Wi-Fi caindo no setor","rede","critica"),("Reset de senha","acesso","baixa")]:
            hd.abrir(t, categoria=cat, prioridade=pri, solicitante="Usuário")
        print(json.dumps(hd.dashboard(), ensure_ascii=False, indent=2))
    elif a.cmd == "novo":
        c = hd.abrir(a.titulo, categoria=a.categoria, prioridade=a.prioridade, solicitante=a.solicitante)
        print(f"Chamado #{c.id} aberto — SLA até {c.prazo_sla:%d/%m %H:%M} UTC")
    elif a.cmd == "listar":
        for c in hd.banco.listar(a.status):
            print(f"#{c.id} [{c.status}] ({c.prioridade}) {c.titulo}")
    elif a.cmd == "dashboard":
        print(json.dumps(hd.dashboard(), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
