"""Valida a distribuição dos roteiros. O comportamento exige conversa real."""
import json
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
PARES = {
    "appsec-dio": "vulnerability-analysis",
    "soc-dio": "blue-team-mentor",
    "carreira-cyber": "cyber-career",
}


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8").strip()


class Mentores(unittest.TestCase):
    def test_registro_e_cabecalhos(self):
        for nome in PARES.values():
            with self.subTest(skill=nome):
                rota = f"skills/{nome}/SKILL.md"
                self.assertIn(f"\x60{rota}\x60", ler("AGENTS.md"))
                inicio, cabecalho, corpo = ler(rota).split("---", 2)
                self.assertEqual(inicio, "")
                campos = dict(linha.split(": ", 1) for linha in cabecalho.strip().splitlines())
                self.assertEqual(campos["name"], nome)
                self.assertTrue(campos["description"])
                self.assertTrue(corpo.strip())
                self.assertTrue(ler(f"skills/{nome}/README.md"))

    def test_plugins_reproduzem_roteiros(self):
        catalogo = json.loads(ler(".agents/plugins/marketplace.json"))
        self.assertEqual(catalogo["name"], "mentores-dio")
        self.assertCountEqual([item["name"] for item in catalogo["plugins"]], PARES.keys())
        for item in catalogo["plugins"]:
            pasta = Path(item["source"]["path"])
            manifesto = json.loads(ler(pasta / ".codex-plugin/plugin.json"))
            self.assertEqual(manifesto["name"], item["name"])
            nome = PARES[item["name"]]
            caminho = pasta / manifesto["skills"] / nome / "SKILL.md"
            self.assertEqual(ler(caminho), ler(f"skills/{nome}/SKILL.md"))
            if nome == "vulnerability-analysis":
                self.assertEqual(
                    ler(caminho.parent / "references/security-basics.md"),
                    ler("agent/knowledge/security-basics.md"),
                )
