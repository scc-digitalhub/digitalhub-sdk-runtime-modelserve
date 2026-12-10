# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

import pytest
from digitalhub.factory.registry import registry
from digitalhub.utils.exceptions import BuilderError
from plugin_contract import check_plugin_package

from digitalhub_runtime_modelserve.entities._commons.enums import EntityKinds


def test_every_declared_kind_is_registered() -> None:
    # It found serving kinds declared but not registered,
    # and two builder modules that could not be imported.
    check_plugin_package("digitalhub_runtime_modelserve", kinds=EntityKinds)


@pytest.mark.parametrize("kind", [kind for kind in EntityKinds if not kind.name.startswith("MODEL_")])
def test_serving_kinds_have_no_runtime_in_the_sdk(kind) -> None:
    with pytest.raises(BuilderError, match="its runs execute only in Core"):
        registry.get_runtime_builder(kind.value)
