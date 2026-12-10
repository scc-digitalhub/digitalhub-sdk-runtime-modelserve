# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from digitalhub_runtime_modelserve.entities import entity_plugins
from digitalhub_runtime_modelserve.entities.model.huggingface.crud import register_huggingface
from digitalhub_runtime_modelserve.entities.model.mlflow.crud import log_mlflow, register_mlflow
from digitalhub_runtime_modelserve.entities.model.ollama.crud import register_ollama
from digitalhub_runtime_modelserve.entities.model.sklearn.crud import log_sklearn, register_sklearn
