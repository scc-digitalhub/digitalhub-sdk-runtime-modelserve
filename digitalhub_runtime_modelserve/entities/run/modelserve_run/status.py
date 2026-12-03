# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import RunStatus


class RunStatusModelserveRun(RunStatus):
    """
    RunStatusModelserveRun status.
    """

    service: dict | None = None
    inference_v2: dict | None = None
    openai: dict | None = None
