# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from digitalhub.plugins import (
    Action,
    BuildRun,
    CrudPlugin,
    ExecFamily,
    ExecutableActions,
    FunctionDef,
    MaterialSpec,
    ModelDef,
    RunDef,
    ServeRun,
    TaskDef,
)

from digitalhub_runtime_modelserve.entities._commons.enums import EntityKinds
from digitalhub_runtime_modelserve.entities.function.mlflowserve.entity import FunctionMlflowserve
from digitalhub_runtime_modelserve.entities.function.modelserve.spec import FunctionSpecModelserve
from digitalhub_runtime_modelserve.entities.function.ollamaserve.spec import FunctionSpecOllamaserve
from digitalhub_runtime_modelserve.entities.function.sglangserve.spec import FunctionSpecSglangserve
from digitalhub_runtime_modelserve.entities.function.teiserve.spec import FunctionSpecTeiserve
from digitalhub_runtime_modelserve.entities.function.vllmserve.spec import FunctionSpecVllmserve
from digitalhub_runtime_modelserve.entities.model.huggingface.crud import register_huggingface
from digitalhub_runtime_modelserve.entities.model.huggingface.status import ModelStatusHuggingface
from digitalhub_runtime_modelserve.entities.model.mlflow.crud import log_mlflow, register_mlflow
from digitalhub_runtime_modelserve.entities.model.mlflow.spec import ModelSpecMlflow
from digitalhub_runtime_modelserve.entities.model.ollama.crud import register_ollama
from digitalhub_runtime_modelserve.entities.model.ollama.status import ModelStatusOllama
from digitalhub_runtime_modelserve.entities.model.sklearn.crud import log_sklearn, register_sklearn
from digitalhub_runtime_modelserve.entities.model.sklearn.spec import ModelSpecSklearn
from digitalhub_runtime_modelserve.entities.run.mlflowserve_build_run.spec import RunSpecMlflowserveBuildRun
from digitalhub_runtime_modelserve.entities.run.mlflowserve_build_run.status import RunStatusMlflowserveBuildRun
from digitalhub_runtime_modelserve.entities.run.mlflowserve_serve_run.spec import RunSpecMlflowserveServeRun
from digitalhub_runtime_modelserve.entities.run.modelserve_run.entity import RunModelserveV2Run
from digitalhub_runtime_modelserve.entities.run.modelserve_run.status import RunStatusModelserveRun
from digitalhub_runtime_modelserve.entities.run.ollamaserve_run.spec import RunSpecOllamaserveRun
from digitalhub_runtime_modelserve.entities.run.sglangserve_run.spec import RunSpecSglangserveRun
from digitalhub_runtime_modelserve.entities.run.sklearnserve_run.spec import RunSpecSklearnserveRun
from digitalhub_runtime_modelserve.entities.run.teiserve_run.spec import RunSpecTeiserveRun
from digitalhub_runtime_modelserve.entities.run.vllmserve_run.spec import RunSpecVllmserveRun
from digitalhub_runtime_modelserve.entities.run.vllmserve_run.status import RunStatusVllmserveRun
from digitalhub_runtime_modelserve.entities.task.mlflowserve_build.spec import TaskSpecMlflowserveBuild
from digitalhub_runtime_modelserve.entities.task.modelserve_serve.spec import TaskSpecModelserveServe

mlflowserve = ExecFamily(
    executable=FunctionDef(EntityKinds.FUNCTION_MLFLOWSERVE, FunctionSpecModelserve, entity=FunctionMlflowserve),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_MLFLOWSERVE_SERVE, TaskSpecModelserveServe),
            run=RunDef(
                EntityKinds.RUN_MLFLOWSERVE_SERVE,
                RunSpecMlflowserveServeRun,
                entity=RunModelserveV2Run,
                status=RunStatusModelserveRun,
            ),
        ),
        ExecutableActions.BUILD: Action(
            task=TaskDef(EntityKinds.TASK_MLFLOWSERVE_BUILD, TaskSpecMlflowserveBuild),
            run=RunDef(
                EntityKinds.RUN_MLFLOWSERVE_BUILD,
                RunSpecMlflowserveBuildRun,
                entity=BuildRun,
                status=RunStatusMlflowserveBuildRun,
            ),
        ),
    },
)

ollamaserve = ExecFamily(
    executable=FunctionDef(EntityKinds.FUNCTION_OLLAMASERVE, FunctionSpecOllamaserve),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_OLLAMASERVE_SERVE, TaskSpecModelserveServe),
            run=RunDef(
                EntityKinds.RUN_OLLAMASERVE_SERVE, RunSpecOllamaserveRun, entity=ServeRun, status=RunStatusModelserveRun
            ),
        ),
    },
)

sglangserve = ExecFamily(
    executable=FunctionDef(EntityKinds.FUNCTION_SGLANGSERVE, FunctionSpecSglangserve),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_SGLANGSERVE_SERVE, TaskSpecModelserveServe),
            run=RunDef(
                EntityKinds.RUN_SGLANGSERVE_SERVE, RunSpecSglangserveRun, entity=ServeRun, status=RunStatusModelserveRun
            ),
        ),
    },
)

sklearnserve = ExecFamily(
    executable=FunctionDef(EntityKinds.FUNCTION_SKLEARNSERVE, FunctionSpecModelserve),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_SKLEARNSERVE_SERVE, TaskSpecModelserveServe),
            run=RunDef(
                EntityKinds.RUN_SKLEARNSERVE_SERVE,
                RunSpecSklearnserveRun,
                entity=RunModelserveV2Run,
                status=RunStatusModelserveRun,
            ),
        ),
    },
)

teiserve = ExecFamily(
    executable=FunctionDef(EntityKinds.FUNCTION_TEISERVE, FunctionSpecTeiserve),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_TEISERVE_SERVE, TaskSpecModelserveServe),
            run=RunDef(
                EntityKinds.RUN_TEISERVE_SERVE, RunSpecTeiserveRun, entity=ServeRun, status=RunStatusModelserveRun
            ),
        ),
    },
)

vllmserve_pooling = ExecFamily(
    executable=FunctionDef(EntityKinds.FUNCTION_VLLMSERVEPOOLING, FunctionSpecVllmserve),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_VLLMSERVEPOOLING_SERVE, TaskSpecModelserveServe),
            run=RunDef(
                EntityKinds.RUN_VLLMSERVEPOOLING_SERVE,
                RunSpecVllmserveRun,
                entity=ServeRun,
                status=RunStatusVllmserveRun,
            ),
        ),
    },
)

vllmserve_speech = ExecFamily(
    executable=FunctionDef(EntityKinds.FUNCTION_VLLMSERVESPEECH, FunctionSpecVllmserve),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_VLLMSERVESPEECH_SERVE, TaskSpecModelserveServe),
            run=RunDef(
                EntityKinds.RUN_VLLMSERVESPEECH_SERVE,
                RunSpecVllmserveRun,
                entity=ServeRun,
                status=RunStatusVllmserveRun,
            ),
        ),
    },
)

vllmserve_text = ExecFamily(
    executable=FunctionDef(EntityKinds.FUNCTION_VLLMSERVETEXT, FunctionSpecVllmserve),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_VLLMSERVETEXT_SERVE, TaskSpecModelserveServe),
            run=RunDef(
                EntityKinds.RUN_VLLMSERVETEXT_SERVE, RunSpecVllmserveRun, entity=ServeRun, status=RunStatusVllmserveRun
            ),
        ),
    },
)

_models = (
    ModelDef(
        EntityKinds.MODEL_HUGGINGFACE,
        MaterialSpec,
        status=ModelStatusHuggingface,
        shortcuts=(CrudPlugin(register_huggingface),),
    ),
    ModelDef(
        EntityKinds.MODEL_MLFLOW, ModelSpecMlflow, shortcuts=(CrudPlugin(log_mlflow), CrudPlugin(register_mlflow))
    ),
    ModelDef(
        EntityKinds.MODEL_OLLAMA,
        MaterialSpec,
        status=ModelStatusOllama,
        shortcuts=(CrudPlugin(register_ollama),),
        schemes=("ollama",),
    ),
    ModelDef(
        EntityKinds.MODEL_SKLEARN, ModelSpecSklearn, shortcuts=(CrudPlugin(log_sklearn), CrudPlugin(register_sklearn))
    ),
)

entity_plugins = (
    *(definition.plugin() for definition in _models),
    *mlflowserve.plugins(),
    *ollamaserve.plugins(),
    *sglangserve.plugins(),
    *sklearnserve.plugins(),
    *teiserve.plugins(),
    *vllmserve_pooling.plugins(),
    *vllmserve_speech.plugins(),
    *vllmserve_text.plugins(),
)
