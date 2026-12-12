from django.conf.urls import include

# TODO: docs

nested_patterns = lambda *x: include(list(x))
nested_namespace = lambda *x: include((list(x[1:]), x[0]), namespace=x[0])
