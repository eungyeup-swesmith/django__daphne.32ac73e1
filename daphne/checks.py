# Django system check to ensure daphne app is listed in INSTALLED_APPS before django.contrib.staticfiles.
from django.core.checks import Error, register


@register()
def check_daphne_installed(app_configs, **kwargs):
    from django.apps import apps
    from django.contrib.staticfiles.apps import StaticFilesConfig

    from daphne.apps import DaphneConfig
