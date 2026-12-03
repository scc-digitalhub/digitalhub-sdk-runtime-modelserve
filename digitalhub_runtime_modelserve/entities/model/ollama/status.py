# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import ModelStatus


class ModelStatusOllama(ModelStatus):
    """ModelStatusOllama status."""

    ollama: dict | None = None
