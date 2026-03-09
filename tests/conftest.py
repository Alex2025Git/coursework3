from pytest import fixture


@fixture()
def data_vac():
    return [
        [2223982],
        {"items": [{"id": "1", "name": "name", "employer": {"name": "name"}, "alternate_url": "alternate_url"}]},
    ]


@fixture()
def data_emp():
    return [[2223982], {"items": [{"id": "1", "name": "name", "open_vacancies": "1"}]}]
