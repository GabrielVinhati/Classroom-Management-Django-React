import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.seeds import seed_data

if __name__ == '__main__':
    print('Iniciando seed...')
    seed_data()
    print('Seed concluído!')

