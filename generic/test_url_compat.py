from django.urls import re_path as url
from django.http import HttpResponse
from django.test import SimpleTestCase, override_settings
from django.urls import reverse

from generic.templatetags.generic_tags import domain_only
from generic.utils.future import resolve_url
from generic.utils.urls import nested_namespace, nested_patterns


def view(request):
    return HttpResponse()


urlpatterns = [
    url(r'^outer/', nested_namespace(
        'outer',
        url(r'^inner/$', view, name='inner'),
    )),
    url(r'^plain/', nested_patterns(
        url(r'^leaf/$', view, name='leaf'),
    )),
]


class UrlCompatibilityTests(SimpleTestCase):
    def test_domain_only_returns_text_host_and_port(self):
        domain = domain_only(
            "https://www.example.com:8443/path?q=sound"
        )

        self.assertEqual(domain, "example.com:8443")
        self.assertIsInstance(domain, str)

    @override_settings(ROOT_URLCONF=__name__)
    def test_nested_helpers_keep_names_and_namespace(self):
        self.assertEqual(reverse('outer:inner'), '/outer/inner/')
        self.assertEqual(reverse('leaf'), '/plain/leaf/')

    @override_settings(ROOT_URLCONF=__name__)
    def test_resolve_url_reverses_names_and_passes_paths(self):
        self.assertEqual(resolve_url('outer:inner'), '/outer/inner/')
        self.assertEqual(resolve_url('/as/is/'), '/as/is/')
