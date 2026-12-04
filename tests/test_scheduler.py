
import subprocess
import tempfile
import unittest
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]


class TestScheduler(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        subprocess.run(
            ["make"],
            cwd=RAIZ,
            check=True
        )

    def executar(self, algoritmo, entrada):
        with tempfile.TemporaryDirectory() as pasta:
            diretorio = Path(pasta)
            arquivo = diretorio / "entrada.txt"

            arquivo.write_text(
                entrada,
                encoding="utf-8"
            )

            processo = subprocess.run(
                [
                    str(RAIZ / "scheduler"),
                    algoritmo,
                    str(arquivo)
                ],
                cwd=diretorio,
                capture_output=True,
                text=True
            )

            saida = diretorio / f"{algoritmo}_aao.out"

            relatorio = ""

            if saida.exists():
                relatorio = saida.read_text()

            return processo, relatorio

    def test_rate(self):
        processo, relatorio = self.executar(
            "rate",
            "10\nT1 5 5 2\n"
        )

        self.assertEqual(processo.returncode, 0)
        self.assertIn("EXECUTION BY RATE", relatorio)
        self.assertIn("COMPLETE EXECUTION\n[T1] 2", relatorio)
        self.assertIn("LOST DEADLINES\n[T1] 0", relatorio)

    def test_edf(self):
        processo, relatorio = self.executar(
            "edf",
            "10\nT1 5 5 2\n"
        )

        self.assertEqual(processo.returncode, 0)
        self.assertIn("EXECUTION BY EDF", relatorio)
        self.assertIn("COMPLETE EXECUTION\n[T1] 2", relatorio)
        self.assertIn("LOST DEADLINES\n[T1] 0", relatorio)

    def test_algoritmo_invalido(self):
        processo, _ = self.executar(
            "invalido",
            "10\nT1 5 5 2\n"
        )

        self.assertNotEqual(processo.returncode, 0)

    def test_periodo_invalido(self):
        processo, _ = self.executar(
            "rate",
            "10\nT1 0 5 2\n"
        )

        self.assertNotEqual(processo.returncode, 0)

    def test_deadline_invalido(self):
        processo, _ = self.executar(
            "edf",
            "10\nT1 4 5 2\n"
        )

        self.assertNotEqual(processo.returncode, 0)

    def test_burst_invalido(self):
        processo, _ = self.executar(
            "rate",
            "10\nT1 5 5 6\n"
        )

        self.assertNotEqual(processo.returncode, 0)

    def test_arquivo_sem_tarefas(self):
        processo, _ = self.executar(
            "edf",
            "10\n"
        )

        self.assertNotEqual(processo.returncode, 0)

    def test_edf_sem_deadlines_perdidos(self):
        processo, relatorio = self.executar(
            "edf",
            "35\nT1 5 5 2\nT2 7 7 4\n"
        )

        self.assertEqual(processo.returncode, 0)

        self.assertIn(
            "LOST DEADLINES\n[T1] 0\n[T2] 0",
            relatorio
        )

    def test_rate_com_deadlines_perdidos(self):
        processo, relatorio = self.executar(
            "rate",
            "35\nT1 5 5 2\nT2 7 7 4\n"
        )

        self.assertEqual(processo.returncode, 0)

        secao = relatorio.split(
            "LOST DEADLINES\n"
        )[1].split(
            "COMPLETE EXECUTION"
        )[0]

        perdidas = sum(
            int(linha.split()[-1])
            for linha in secao.splitlines()
            if linha.strip()
        )

        self.assertGreater(perdidas, 0)


if __name__ == "__main__":
    unittest.main()
