import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))
from main import HistoricoNavegacao


if __name__ == "__main__":
    historico = HistoricoNavegacao()
    historico.push("google.com")
    historico.push("github.com")
    historico.push("docs.python.org")
    historico.top()

    historico.pop()
    historico.top()

    historico.pop()
    historico.pop()
    historico.pop()
