from django.core.management import BaseCommand

from lms.models import Course, Lesson
from users.models import Payment, User


class Command(BaseCommand):
    help = 'Заполнение базы данных тестовыми платежами'

    def handle(self, *args, **options):
        user = User.objects.first()
        if not user:
            self.stdout.write(self.style.ERROR('В базе нет ни одного пользователя. Сначала создайте user'))
            return

        course = Course.objects.first()
        lesson = Lesson.objects.first()

        payments_data = [
            {
                "user": user,
                "paid_course": course,
                "paid_lesson": None,
                "amount": 178000,
                "payment_method": "transfer",
            },
            {
                "user": user,
                "paid_course": None,
                "paid_lesson": lesson,
                "amount": 4800,
                "payment_method": "cash",
            },
        ]

        for payment_data in payments_data:
            Payment.objects.create(**payment_data)

        self.stdout.write(self.style.SUCCESS('Тестовые платежи успешно добавлены в базу данных'))
