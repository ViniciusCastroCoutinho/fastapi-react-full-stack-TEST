"""Fábrica de dados de usuário para os testes automatizados."""

import itertools
import random
import string

# Contador sequencial: garante unicidade mesmo se o sufixo aleatório repetir.
_sequence = itertools.count(1)


def _random_text(k=6):
    return "".join(random.choices(string.ascii_lowercase, k=k))


def make_user(**overrides):
    """Devolve {"name", "email"} únicos e válidos; campos podem ser fixados."""
    tag = f"{next(_sequence)}{_random_text()}"
    user = {"name": f"user{tag}", "email": f"user{tag}@example.com"}
    user.update(overrides)
    return user
