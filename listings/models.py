from django.db import models
from django.conf import settings

YEMEN_CITIES = [
    ('صنعاء', 'صنعاء'), ('عدن', 'عدن'), ('تعز', 'تعز'),
    ('الحديدة', 'الحديدة'), ('إب', 'إب'), ('ذمار', 'ذمار'),
    ('المكلا', 'المكلا'), ('مأرب', 'مأرب'), ('عمران', 'عمران'),
    ('سيئون', 'سيئون'), ('لحج', 'لحج'), ('أبين', 'أبين'),
    ('شبوة', 'شبوة'), ('البيضاء', 'البيضاء'), ('حجة', 'حجة'),
    ('صعدة', 'صعدة'),
]

FUEL_TYPES = [
    ('petrol', 'بنزين'),
    ('diesel', 'ديزل'),
    ('hybrid', 'هجين'),
    ('electric', 'كهربائي'),
]

TRANSMISSION_TYPES = [
    ('automatic', 'أوتوماتيك'),
    ('manual', 'يدوي'),
]

CONDITION_TYPES = [
    ('used', 'مستعمل'),
    ('new', 'جديد'),
    ('accident', 'حادث'),
]

STATUS_TYPES = [
    ('active', 'نشط'),
    ('sold', 'مباع'),
    ('hidden', 'مخفي'),
]


class CarListing(models.Model):
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='listings',
        verbose_name='البائع'
    )
    make = models.CharField(max_length=100, verbose_name='الماركة')
    model = models.CharField(max_length=100, verbose_name='الموديل')
    year = models.IntegerField(verbose_name='سنة الصنع')
    trim = models.CharField(max_length=100, blank=True, verbose_name='الفئة')
    condition = models.CharField(max_length=20, choices=CONDITION_TYPES, default='used', verbose_name='الحالة')
    mileage = models.IntegerField(null=True, blank=True, verbose_name='المسافة (كم)')
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPES, verbose_name='نوع الوقود')
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_TYPES, verbose_name='ناقل الحركة')
    color = models.CharField(max_length=50, blank=True, verbose_name='اللون')
    price = models.DecimalField(max_digits=15, decimal_places=0, verbose_name='السعر')
    is_negotiable = models.BooleanField(default=True, verbose_name='قابل للتفاوض')
    city = models.CharField(max_length=100, choices=YEMEN_CITIES, verbose_name='المدينة')
    description = models.TextField(blank=True, verbose_name='الوصف')
    whatsapp_number = models.CharField(max_length=20, blank=True, verbose_name='واتساب')
    status = models.CharField(max_length=20, choices=STATUS_TYPES, default='active', verbose_name='الحالة')
    views_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'إعلان'
        verbose_name_plural = 'الإعلانات'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.make} {self.model} {self.year}'


class ListingImage(models.Model):
    listing = models.ForeignKey(CarListing, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='listings/%Y/%m/')
    is_primary = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']


class Favorite(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    listing = models.ForeignKey(CarListing, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'listing')