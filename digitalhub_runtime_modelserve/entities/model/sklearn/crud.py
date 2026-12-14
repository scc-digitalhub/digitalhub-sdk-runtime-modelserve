# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import typing

from digitalhub.plugins import SourcesOrListOfSources, log_base_model, register_base_model

from digitalhub_runtime_modelserve.entities._commons.enums import EntityKinds

if typing.TYPE_CHECKING:
    from digitalhub.plugins import Model


def log_sklearn(
    project: str,
    source: SourcesOrListOfSources,
    name: str | None = None,
    drop_existing: bool = False,
    path: str | None = None,
    description: str | None = None,
    labels: list[str] | None = None,
    version: str | None = None,
    framework: str | None = None,
    algorithm: str | None = None,
    parameters: dict | None = None,
    **kwargs,
) -> Model:
    """
    Create and upload a scikit-learn model entity.

    Parameters
    ----------
    project : str
        Project name.
    name : str, optional
        Entity name. If omitted, it is inferred from ``source``.
    source : SourcesOrListOfSources
        Local model source path or paths.
    drop_existing : bool, default=False
        Whether to drop existing entity with the same name.
    path : str, optional
        Destination path. If omitted, it is generated.
    description : str, optional
        Human-readable entity description.
    labels : list[str], optional
        Entity labels.
    version : str, optional
        Entity version.
    framework : str, optional
        Model framework.
    algorithm : str, optional
        Model algorithm.
    parameters : dict, optional
        Model parameters.
    **kwargs : dict
        Additional model specification parameters.

    Returns
    -------
    Model
        Created scikit-learn model entity with uploaded files.

    Examples
    --------
    Log a scikit-learn model from a local artifact file:

    ```python
    import digitalhub as dh

    model = dh.log_sklearn(
        project="my-project",
        name="churn-classifier",
        source="./models/churn-classifier.joblib",
        algorithm="RandomForestClassifier",
    )
    ```
    """
    return log_base_model(
        project=project,
        name=name,
        kind=EntityKinds.MODEL_SKLEARN.value,
        source=source,
        drop_existing=drop_existing,
        path=path,
        version=version,
        description=description,
        labels=labels,
        framework=framework,
        algorithm=algorithm,
        parameters=parameters,
        **kwargs,
    )


def register_sklearn(
    project: str,
    source: SourcesOrListOfSources,
    name: str | None = None,
    uuid: str | None = None,
    version: str | None = None,
    description: str | None = None,
    labels: list[str] | None = None,
    embedded: bool = False,
    extensions: list[dict] | None = None,
    framework: str | None = None,
    algorithm: str | None = None,
    parameters: dict | None = None,
    **kwargs,
) -> Model:
    """
    Register a scikit-learn model entity for an existing source.

    Parameters
    ----------
    project : str
        Project name.
    source : SourcesOrListOfSources
        Path or URI of the existing model.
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
    framework : str, optional
        Model framework.
    algorithm : str, optional
        Model algorithm.
    parameters : dict, optional
        Model parameters.
    **kwargs : dict
        Additional model specification parameters.

    Returns
    -------
    Model
        Registered scikit-learn model entity.

    Examples
    --------
    Register a scikit-learn model that already exists in remote storage:

    ```python
    import digitalhub as dh

    model = dh.register_sklearn(
        project="my-project",
        name="registered-churn-classifier",
        source="s3://my-bucket/models/churn-classifier.joblib",
        algorithm="RandomForestClassifier",
    )
    ```
    """
    return register_base_model(
        project=project,
        source=source,
        entity_kind=EntityKinds.MODEL_SKLEARN.value,
        name=name,
        uuid=uuid,
        version=version,
        description=description,
        labels=labels,
        embedded=embedded,
        extensions=extensions,
        framework=framework,
        algorithm=algorithm,
        parameters=parameters,
        **kwargs,
    )
