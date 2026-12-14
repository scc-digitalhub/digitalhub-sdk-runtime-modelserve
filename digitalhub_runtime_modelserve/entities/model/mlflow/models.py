# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import SectionModel


class Signature(SectionModel):
    """MLflow model signature."""

    inputs: str | None = None
    outputs: str | None = None
    params: str | None = None

    def to_dict(self):
        return self.model_dump()


class Dataset(SectionModel):
    """MLflow model dataset."""

    name: str | None = None
    digest: str | None = None
    profile: str | None = None
    dataset_schema: str | None = None
    source: str | None = None
    source_type: str | None = None

    def to_dict(self):
        return self.model_dump()
