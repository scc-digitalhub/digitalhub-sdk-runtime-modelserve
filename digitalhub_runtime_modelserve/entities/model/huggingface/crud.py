# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import typing

from digitalhub.plugins import SourcesOrListOfSources, register_base_model

from digitalhub_runtime_modelserve.entities._commons.enums import EntityKinds

if typing.TYPE_CHECKING:
    from digitalhub.plugins import Model


def register_huggingface(
    project: str,
    source: SourcesOrListOfSources,
    name: str | None = None,
    uuid: str | None = None,
    version: str | None = None,
    description: str | None = None,
    labels: list[str] | None = None,
    embedded: bool = False,
    extensions: list[dict] | None = None,
) -> Model:
    """
    Register a Hugging Face model entity for an existing source.

    Parameters
    ----------
    project : str
        Project name.
    source : SourcesOrListOfSources
        Hugging Face URI of the existing model.
    name : str, optional
        Entity name. If omitted, it is inferred from ``source``.
    uuid : str, optional
        Entity identifier.
    version : str, optional
        Entity version.
    description : str, optional
        Human-readable entity description.
    labels : list[str], optional
        Entity labels.
    embedded : bool, default=False
        Whether to embed the entity specification in the project specification.
    extensions : list[dict], optional
        Extensions that Core creates with the entity, as ``{name, kind, **spec}``:
        the name is optional and every other field goes in the spec.

    Returns
    -------
    Model
        Registered Hugging Face model entity.

    Examples
    --------
    Register a Hugging Face model that already exists in remote storage:

    ```python
    import digitalhub as dh

    model = dh.register_huggingface(
        project="my-project",
        name="registered-text-classifier",
        source="hf://my-org/text-classifier",
    )
    ```
    """
    return register_base_model(
        project=project,
        source=source,
        entity_kind=EntityKinds.MODEL_HUGGINGFACE.value,
        name=name,
        uuid=uuid,
        version=version,
        description=description,
        labels=labels,
        embedded=embedded,
        extensions=extensions,
    )
