from django import template

register = template.Library()

@register.filter(name='has_group')
def has_group(user, group_name):
    print("Grupos:",", ".join([group.name for group in user.groups.all()]))
    return user.groups.filter(name=group_name).exists()
