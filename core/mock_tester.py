import requests


def check_api_endpoint(base_url, path, method="GET", params=None, body=None):
    """
    Check an API endpoint using HTTP requests.
    """

    url = base_url.rstrip("/") + "/" + path.lstrip("/")

    try:
        response = requests.request(
            method=method.upper(),
            url=url,
            params=params,
            json=body,
            timeout=5
        )

        return {
            "success": response.ok,
            "status_code": response.status_code,
            "response": response.text[:1000]
        }

    except requests.RequestException as error:
        return {
            "success": False,
            "status_code": None,
            "response": str(error)
        }