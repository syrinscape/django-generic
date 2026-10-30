from copy import deepcopy
from unittest import TestCase

from django.test import override_settings
from six.moves import reload_module

from generic.utils import testing


class TemplateContextSettingsTests(TestCase):
    def check_processors(self, processors):
        templates = [{
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "OPTIONS": {"context_processors": processors},
        }]
        original = deepcopy(templates)
        try:
            with override_settings(TEMPLATES=templates):
                reload_module(testing)
                actual = testing.ADMIN_TEMPLATES[0]["OPTIONS"]["context_processors"]
                request = "django.template.context_processors.request"
                self.assertEqual(actual.count(request), 1)
                self.assertEqual(actual[0], processors[0])
                self.assertEqual(templates, original)
        finally:
            reload_module(testing)

    def test_tuple_without_request_processor_gets_an_owned_list(self):
        self.check_processors(("django.template.context_processors.static",))

    def test_existing_request_processor_is_not_duplicated(self):
        self.check_processors(("django.template.context_processors.request",))

    def test_list_without_request_processor_does_not_mutate_settings(self):
        self.check_processors(["django.template.context_processors.static"])
