# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import CoreServiceType, ServeSpecMixin
from pydantic import Field


class ModelserveServeSpecMixin(ServeSpecMixin):
    """Specification fields shared by ModelServe tasks and runs."""

    service_type: CoreServiceType | None = Field(default=None, json_schema_extra={"default": "ClusterIP"})
