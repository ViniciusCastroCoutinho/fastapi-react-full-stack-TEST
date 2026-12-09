"""Runner usado pelo mutmut (ver setup.cfg na raiz do repositório).

Roda a suíte de unidade e a de API in-process (não precisam de servidor)
contra o código do backend com o mutante aplicado.

O mutmut 2.x só considera um mutante "morto" quando o pytest sai com
código 1. Se o mutante quebra a importação do módulo (por exemplo,
`router = None`), o pytest sai com código 4 (erro de coleta) e o mutmut
o contaria como sobrevivente. Aqui qualquer código diferente de 0 vira 1:
se a suíte não passa, o mutante foi detectado.
"""

import subprocess
import sys
from pathlib import Path

TEST_SUITE = Path(__file__).resolve().parent.parent

result = subprocess.run(
    [
        sys.executable, "-m", "pytest",
        "-x", "-q",
        "-o", "addopts=",
        "-p", "no:cacheprovider",
        "tests_unit",
        "tests_api/inprocess",
    ],
    cwd=TEST_SUITE,
)

sys.exit(0 if result.returncode == 0 else 1)
