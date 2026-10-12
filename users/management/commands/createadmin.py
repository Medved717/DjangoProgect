from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model


class Command(BaseCommand):

    def handle(self, *args, **options):
        User = get_user_model()
        user = User.objects.create(
            email='admin@admin.ru',
            username='admin',
            phone_number='89999999999',
            first_name='Ivan',
            last_name='Ivanov'
        )

        user.set_password = '123qwe'
        user.is_staff = True
        user.is_superuser = True
        user.save()
        return self.stdout.write(
            self.style.SUCCESS(f'Поздравляю, Вы зарегистрировали пользователя с идентификатором {user.email}'))
