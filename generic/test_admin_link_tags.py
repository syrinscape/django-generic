from django.contrib.auth.models import Group
from django.template import Context, Engine
from django.test import RequestFactory, SimpleTestCase, override_settings


class StaffUser(object):
    is_authenticated = True
    is_staff = True

    def has_perm(self, permission):
        return permission == "auth.change_group"


class AnonymousUser(object):
    is_authenticated = False
    is_staff = False


@override_settings(ROOT_URLCONF="generic.tests")
class AdminLinkTagTests(SimpleTestCase):
    engine = Engine(
        libraries={"generic_tags": "generic.templatetags.generic_tags"},
    )
    template = engine.from_string(
        "{% load generic_tags %}"
        "{% get_change_link obj url_only=True as link %}"
        "{% if link %}[{{ link }}]{% else %}none{% endif %}"
    )

    def render(self, user):
        request = RequestFactory().get("/groups/")
        request.user = user
        return self.template.render(
            Context({"obj": Group(pk=7), "request": request})
        )

    def test_get_change_link_assigns_link_for_permitted_staff(self):
        self.assertEqual(
            self.render(StaffUser()),
            "[/admin/auth/group/7/change/?_return_url=%2Fgroups%2F]",
        )

    def test_get_change_link_assigns_nothing_for_anonymous_users(self):
        self.assertEqual(self.render(AnonymousUser()), "none")
