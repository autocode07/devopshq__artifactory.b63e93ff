from requests.auth import AuthBase


class XJFrogArtApiAuth(AuthBase):
    """Attaches X-JFrog-Art-Api Authentication to the given Request object."""

    def __init__(self, apikey):
        """TODO: Implement this function"""
        pass

    def __eq__(self, other):
        """TODO: Implement this function"""
        pass

    def __ne__(self, other):
        """TODO: Implement this function"""
        pass

    def __call__(self, r):
        """TODO: Implement this function"""
        pass
