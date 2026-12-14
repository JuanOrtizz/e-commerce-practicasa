from django import template

register = template.Library()


@register.filter
def absolute_url(url, site_url):
    if not url:
        return ''
    if url.startswith(('http://', 'https://')):
        return url
    return f"{site_url.rstrip('/')}{url}"
