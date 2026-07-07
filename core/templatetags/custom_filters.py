from django import template

register = template.Library()


@register.filter
def attr(obj, name):
    value = getattr(obj, name, None)

    if value is None or value == '':
        return '-'

    return value
