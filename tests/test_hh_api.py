from unittest.mock import Mock, patch

from src.hh_api import HeadHunterAPI


@patch("requests.get")
def test_api_200(mock_get, data_vac):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"items": [{"тест": "тест"}]}
    mock_get.return_value = mock_response

    assert HeadHunterAPI(data_vac[0])._BaseHeadHunterAPI__connect_api() == True


@patch("requests.get")
def test_api_404(mock_get, data_vac):
    mock_response = Mock()
    mock_response.status_code = 404

    mock_get.return_value = mock_response

    assert HeadHunterAPI(data_vac[0])._BaseHeadHunterAPI__connect_api() == False


@patch("requests.get")
def test_get_api_hh_vac(mock_get, data_vac):

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = data_vac[1]

    mock_get.return_value = mock_response

    assert HeadHunterAPI(data_vac[0]).get_vacancies()[0] == ["1", "name", "name", 0, "alternate_url"]


@patch("requests.get")
def test_get_api_hh_emp(mock_get, data_emp):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = data_emp[1]

    mock_get.return_value = mock_response

    assert HeadHunterAPI(data_emp[0]).get_employers()[0] == [None, None, None]
