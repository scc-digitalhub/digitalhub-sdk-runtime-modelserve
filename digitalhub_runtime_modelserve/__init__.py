# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from digitalhub_runtime_modelserve.entities import entity_plugins
from digitalhub_runtime_modelserve.entities.function.kubeaiservespeechtotext.crud import (
    new_function_kubeaiservespeechtotext,
)
from digitalhub_runtime_modelserve.entities.function.kubeaiservetext.crud import new_function_kubeaiservetext
from digitalhub_runtime_modelserve.entities.function.mlflowserve.crud import new_function_mlflowserve
from digitalhub_runtime_modelserve.entities.function.ollamaserve.crud import new_function_ollamaserve
from digitalhub_runtime_modelserve.entities.function.sglangserve.crud import new_function_sglangserve
from digitalhub_runtime_modelserve.entities.function.sklearnserve.crud import new_function_sklearnserve
from digitalhub_runtime_modelserve.entities.function.teiserve.crud import new_function_teiserve
from digitalhub_runtime_modelserve.entities.function.vllmservepooling.crud import new_function_vllmservepooling
from digitalhub_runtime_modelserve.entities.function.vllmservespeech.crud import new_function_vllmservespeech
from digitalhub_runtime_modelserve.entities.function.vllmservetext.crud import new_function_vllmservetext
from digitalhub_runtime_modelserve.entities.model.huggingface.crud import register_huggingface
from digitalhub_runtime_modelserve.entities.model.mlflow.crud import log_mlflow, register_mlflow
from digitalhub_runtime_modelserve.entities.model.ollama.crud import register_ollama
from digitalhub_runtime_modelserve.entities.model.sklearn.crud import log_sklearn, register_sklearn

__all__ = [
    "entity_plugins",
    "log_mlflow",
    "log_sklearn",
    "new_function_kubeaiservespeechtotext",
    "new_function_kubeaiservetext",
    "new_function_mlflowserve",
    "new_function_ollamaserve",
    "new_function_sglangserve",
    "new_function_sklearnserve",
    "new_function_teiserve",
    "new_function_vllmservepooling",
    "new_function_vllmservespeech",
    "new_function_vllmservetext",
    "register_huggingface",
    "register_mlflow",
    "register_ollama",
    "register_sklearn",
]
