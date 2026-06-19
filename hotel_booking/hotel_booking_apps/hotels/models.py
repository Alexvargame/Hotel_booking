from django.db import models



class Hotel(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField()
    address = models.CharField(max_length=100)
    rating = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Отель'
        verbose_name_plural = 'Отели'

    def __str__(self):
        return f"{self.name}: {self.address}"

class RoomType(models.Model):
    name = models.CharField(max_length=20)
    description = models.TextField()
    capacity = models.IntegerField()
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Тип номера'
        verbose_name_plural = 'Типы номеров'

    def __str__(self):
        return f"{self.name}: {self.capacity}"
class RoomTypePhoto(models.Model):
    room_type = models.ForeignKey(RoomType, related_name='photos', on_delete=models.CASCADE)  # добавить
    url = models.URLField()
    order = models.IntegerField(default=0)  # порядок фото

    class Meta:
        verbose_name = 'Фото'
        verbose_name_plural = 'Фото'
        ordering = ['order']


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, related_name='rooms', on_delete=models.CASCADE)
    room_type = models.ForeignKey(RoomType, related_name='rooms_for_type', on_delete=models.CASCADE)
    number = models.CharField(max_length=10)
    floor = models.CharField(max_length=5)
    is_available = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Номер'
        verbose_name_plural = 'Номера'

    def __str__(self):
        return f"{self.hotel}:{self.room_type}: {self.number}"
