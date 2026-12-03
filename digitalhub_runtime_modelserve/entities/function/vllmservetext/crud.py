# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import typing

from digitalhub.entities.function.crud import new_function

from digitalhub_runtime_modelserve.entities._commons.enums import EntityKinds

if typing.TYPE_CHECKING:
    from digitalhub.plugins import Function


def new_function_vllmservetext(
    project: str,
    name: str,
    url: str,
    model_name: str | None = None,
    image: str | None = None,
    adapters: list[dict] | None = None,
    uuid: str | None = None,
    version: str | None = None,
    description: str | None = None,
    labels: list[str] | None = None,
    embedded: bool = False,
) -> Function:
    """
    Create a VLLM text function entity.

    Examples
    --------
    Create a text-generation service from a Hugging Face model:

    ```python
    import digitalhub as dh

    model = dh.register_huggingface(project="my-project", source="hf://meta-llama/Meta-Llama-3-8B-Instruct")
    function = dh.new_function_vllmservetext(
        project="my-project",
        name="text-generation-service",
        url=model.key,
    )
    ```
    """
    return new_function(
        project=project,
        name=name,
        kind=EntityKinds.FUNCTION_VLLMSERVETEXT.value,
        uuid=uuid,
        version=version,
        description=description,
        labels=labels,
        embedded=embedded,
        model_name=model_name,
        image=image,
        adapters=adapters,
        url=url,
    )
