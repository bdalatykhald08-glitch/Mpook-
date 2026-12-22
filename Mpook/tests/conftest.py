import pytest
from rest_framework.test import APIClient
from Mpook.factory import ProfileFactory


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def normal_user(db):
    return ProfileFactory(verified=False)


@pytest.fixture
def owner(db):
    return ProfileFactory(verified=True)


@pytest.fixture
def writer(db):
    return ProfileFactory(verified=True)

