from unittest import mock

import pytest
from threedi_schema import models, ThreediDatabase

from threedi_modelchecker.config import CHECKS, Config
from threedi_modelchecker.model_checks import (
    BaseCheck,
    get_epsg_data_from_raster,
    LocalContext,
    ThreediModelChecker,
)
from threedi_modelchecker.tests import factories
from threedi_modelchecker.tests.test_checks_raster import create_geotiff


@pytest.fixture
def model_checker(threedi_db):
    with mock.patch.object(ThreediDatabase, "schema"):
        return ThreediModelChecker(threedi_db)


@pytest.mark.parametrize(
    "context",
    [
        {},
        None,
        {"context_type": "local"},
        {"base_path": "<db>"},
        {"context_type": "local", "base_path": "<db>"},
    ],
)
def test_context_local(threedi_db, context):
    if context is not None and context.get("base_path") == "<db>":
        context["base_path"] = threedi_db.base_path
    with mock.patch.object(ThreediDatabase, "schema"):
        model_checker = ThreediModelChecker(threedi_db, context)
    assert model_checker.context.base_path == threedi_db.base_path


@pytest.mark.parametrize(
    "context",
    [
        {"context_type": "server", "available_rasters": {"foo": "bar"}},
    ],
)
def test_context_server(threedi_db, context):
    with mock.patch.object(ThreediDatabase, "schema"):
        model_checker = ThreediModelChecker(threedi_db, context)
    assert model_checker.context.available_rasters == {"foo": "bar"}


@pytest.mark.filterwarnings("error::")
def test_get_model_error_iterator(model_checker):
    errors = list(model_checker.errors(level="info"))
    assert len(errors) == 0


@pytest.mark.parametrize(
    "ratio, expected_errors",
    [(None, [3]), (-0.1, [1121]), (0, []), (0.5, []), (1, []), (1.1, [1121])],
)
def test_pump_implicit_ratio(session, ratio, expected_errors):
    factories.NumericalSettingsFactory(pump_implicit_ratio=ratio)
    errors = [
        check.error_code
        for check in Config([models.NumericalSettings]).iter_checks()
        if check.column_name == "numerical_settings.pump_implicit_ratio"
        and check.get_invalid(session)
    ]
    assert errors == expected_errors


def id_func(param):
    if isinstance(param, BaseCheck):
        return "check {}-".format(param.error_code)
    return repr(param)


@pytest.mark.filterwarnings("error::")
@pytest.mark.parametrize("check", CHECKS, ids=id_func)
def test_individual_checks(threedi_db, check):
    with threedi_db.get_session() as session:
        session.model_checker_context = LocalContext(base_path=threedi_db.base_path)
        assert len(check.get_invalid(session)) == 0


def test_get_epsg_data_from_raster_empty_schema(session):
    epsg_code, epsg_name = get_epsg_data_from_raster(session)
    assert epsg_code is None
    assert epsg_name == ""


def test_get_epsg_data_from_raster(session, threedi_db, tmp_path):
    old_context_path = session.model_checker_context.base_path
    session.model_checker_context.base_path = tmp_path
    create_geotiff(tmp_path / "rasters" / "raster.tiff", epsg=28992)
    factories.ModelSettingsFactory(dem_file="raster.tiff")
    epsg_code, epsg_name = get_epsg_data_from_raster(session)
    assert epsg_code == 28992
    assert epsg_name == "model_settings.dem_file"
    session.model_checker_context.base_path = old_context_path
