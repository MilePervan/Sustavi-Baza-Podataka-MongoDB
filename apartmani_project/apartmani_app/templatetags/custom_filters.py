# your_app/templatetags/custom_filters.py

from django import template

register = template.Library()

@register.filter
def get_object_id(value):
    return value.get('_id')