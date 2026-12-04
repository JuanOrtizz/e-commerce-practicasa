import pytest
from django.test import override_settings


@pytest.fixture(autouse=True)
def _configuracion_email_tests():
    with override_settings(
        EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
        DEFAULT_FROM_EMAIL='no-responder@example.com',
        EMAIL_COMERCIO='comercio@example.com',
    ):
        yield


@pytest.fixture(autouse=True)
def _media_aislada(tmp_path, settings):
    settings.MEDIA_ROOT = tmp_path / 'media'
    settings.MEDIA_URL = '/media/'
    settings.STORAGES = {
        **settings.STORAGES,
        'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
        'staticfiles': {
            'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage',
        },
    }
