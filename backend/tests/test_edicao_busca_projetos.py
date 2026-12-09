from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from pydantic import ValidationError
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.projetos import repository, service
from app.projetos.models import Projeto
from app.projetos.schemas import ProjetoCriar, ProjetoEditar
from app.projetos.erros import SemPermissao
from app.usuarios.models import Usuario
from app.videos.models import Corte
from app.ia.models import Mensagem, Referencia


@pytest.fixture
def db():
    engine = create_engine("sqlite://")
    Projeto.__table__.create(engine)
    with Session(engine) as session:
        yield session
    engine.dispose()


def test_busca_parcial_sem_distinguir_maiusculas_e_isolada(db):
    repository.criar(db, 1, {"titulo": "Video Natal"})
    repository.criar(db, 1, {"titulo": "Outro"})
    repository.criar(db, 2, {"titulo": "Natal privado"})
    assert [p.titulo for p in repository.listar(db, 1, "NATAL")] == ["Video Natal"]
    assert len(repository.listar(db, 1, "")) == 2
    assert repository.listar(db, 1, "%") == []


def test_edicao_persiste_e_preserva_proprietario(db):
    usuario = SimpleNamespace(id=1)
    projeto = repository.criar(db, 1, {"titulo": "Original"})
    service.editar(db, usuario, projeto.id, ProjetoEditar(titulo=" Novo ").model_dump())
    db.expire_all()
    salvo = repository.buscar(db, projeto.id)
    assert salvo.titulo == "Novo"
    assert salvo.dono_id == 1
    assert repository.listar(db, 1, "Original") == []


def test_edicao_de_outro_usuario_e_rejeitada(db):
    projeto = repository.criar(db, 2, {"titulo": "Privado"})
    with pytest.raises(SemPermissao):
        service.editar(db, SimpleNamespace(id=1), projeto.id, {"titulo": "Alterado"})
    assert repository.buscar(db, projeto.id).titulo == "Privado"


@pytest.mark.parametrize("schema", [ProjetoCriar, ProjetoEditar])
@pytest.mark.parametrize("titulo", ["", "   ", "x" * 201])
def test_titulo_invalido(schema, titulo):
    with pytest.raises(ValidationError):
        schema(titulo=titulo)
