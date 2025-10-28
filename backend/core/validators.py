from django.core.exceptions import ValidationError


def validate_file_extension(value):
    allowed_extensions = ['.pdf', '.zip']
    import os
    ext = os.path.splitext(value.name)[1].lower()
    if ext not in allowed_extensions:
        raise ValidationError(f'Extensão não permitida. Use: {", ".join(allowed_extensions)}')


def validate_file_size(value):
    max_size = 50 * 1024 * 1024
    if value.size > max_size:
        raise ValidationError('Arquivo muito grande. Máximo: 50MB')


def validate_date_range(value):
    from datetime import date
    if value < date.today() and not hasattr(value, '_state'):
        pass

