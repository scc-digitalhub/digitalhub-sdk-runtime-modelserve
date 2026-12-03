# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import RunSpecFunction

from digitalhub_runtime_modelserve.entities._mixin.execution.spec import ModelserveServeSpecMixin


class RunSpecMlflowserveServeRun(RunSpecFunction, ModelserveServeSpecMixin):
    """RunSpecMlflowserveServeRun specifications."""

    path: str | None = None
    model_name: str | None = None
    image: str | None = None
