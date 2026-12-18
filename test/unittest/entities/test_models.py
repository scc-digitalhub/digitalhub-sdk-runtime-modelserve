# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from unittest.mock import Mock

from digitalhub.entities._processors.context.crud import ContextEntityCRUDProcessor

from digitalhub_runtime_modelserve import register_ollama


def test_register_ollama_keeps_the_ollama_uri_as_path(monkeypatch) -> None:
    monkeypatch.setattr(ContextEntityCRUDProcessor, "create_context_entity", Mock(side_effect=lambda obj: obj))

    model = register_ollama(project="my-project", source="ollama://llama3:latest")

    assert model.kind == "ollama"
    assert model.spec.path == "ollama://llama3:latest"
    assert model.name == "llama3-latest"
