import logging
from django.db import models
import requests

logger = logging.getLogger(__name__)


class CourierType(models.Model):
    code = models.CharField(
        max_length=20,
        unique=True,
        verbose_name='Системный код (foot/car/express)',
    )
    name = models.CharField(max_length=50, verbose_name='Название типа доставки')

    class Meta:
        verbose_name = 'Тип доставки'
        verbose_name_plural = 'Типы доставки'

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('in_progress', 'В пути'),
        ('delivered', 'Доставлен'),
        ('canceled', 'Отменен'),
    ]

    address = models.CharField(max_length=255, verbose_name='Адрес доставки')
    distance = models.FloatField(verbose_name='Расстояние (км)')
    courier_type = models.ForeignKey(
        CourierType, on_delete=models.PROTECT, verbose_name='Тип доставки'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name='Статус заказа',
    )
    total_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Итоговая стоимость (руб.)',
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name='Дата создания'
    )

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

    def __str__(self):
        return f'Заказ #{self.id} — {self.address}'

    def fetch_delivery_cost(self):
        flask_url = 'http' + '://127.0.0.1' + ':5001/api/calculate'
        payload = {
            'delivery_type': self.courier_type.code,
            'distance': self.distance,
        }
        try:
            response = requests.post(flask_url, json=payload, timeout=3)
            response.raise_for_status()
            return response.json().get('cost')
        except requests.RequestException as e:
            logger.error(f'Ошибка связи с микросервисом расчетов: {e}')
            return None

    def save(self, *args, **kwargs):
        calculated_cost = self.fetch_delivery_cost()
        if calculated_cost is not None:
            self.total_cost = calculated_cost
        super().save(*args, **kwargs)
