# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import CoreServiceType, Spec
from pydantic import Field


class ModelserveServeSpecMixin(Spec):
    """Specification fields shared by ModelServe tasks and runs."""

    replicas: int | None = Field(default=None, ge=0)
    service_type: CoreServiceType | None = Field(default=None, json_schema_extra={"default": "ClusterIP"})
    service_name: str | None = None
