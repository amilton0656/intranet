from django import template

register = template.Library()


@register.filter
def brl(value):
    """Formata número como moeda brasileira: R$ 1.234.567,89"""
    if value is None:
        return ''
    try:
        v = float(value)
    except (TypeError, ValueError):
        return ''
    formatted = f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return f'R$\xa0{formatted}'


@register.filter
def first_word(value):
    """Primeira palavra, capitalizada: 'EVOLUTION EMPREENDIMENTO (256)' -> 'Evolution'."""
    if not value:
        return ''
    return str(value).split()[0].capitalize()
