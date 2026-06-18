from django.contrib.auth.models import AbstractUser
from django.db import models

YEMEN_CITIES = [
    ('صنعاء', 'صنعاء'),
    ('عدن', 'عدن'),
    ('تعز', 'تعز'),
    ('الحديدة', 'الحديدة'),
    ('إب', 'إب'),
    ('ذمار', 'ذمار'),
    ('المكلا', 'المكلا'),
    ('سيئون', 'سيئون'),
    ('مأرب', 'مأرب'),
    ('عمران', 'عمران'),
    ('لحج', 'لحج'),
    ('أبين', 'أبين'),
    ('شبوة', 'شبوة'),
    ('البيضاء', 'البيضاء'),
    ('حجة', 'حجة'),
    ('صعدة', 'صعدة'),
]


class UserProfile(AbstractUser):
    phone_number = models.CharField(max_length=20, blank=True, verbose_name='رقم الهاتف')
    whatsapp_number = models.CharField(max_length=20, blank=True, verbose_name='رقم واتساب')
    city = models.CharField(max_length=100, choices=YEMEN_CITIES, blank=True, verbose_name='المدينة')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='الصورة الشخصية')
    bio = models.TextField(blank=True, verbose_name='نبذة')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'مستخدم'
        verbose_name_plural = 'المستخدمون'

    def __str__(self):
        return self.username