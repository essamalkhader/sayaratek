from django.shortcuts import render
from listings.models import CarListing

YEMEN_CITIES = [
    'صنعاء', 'عدن', 'تعز', 'الحديدة', 'إب',
    'ذمار', 'المكلا', 'مأرب', 'عمران', 'سيئون',
    'لحج', 'أبين', 'شبوة', 'البيضاء', 'حجة',
    'صعدة',
]

def homepage(request):
    try:
        latest_listings = CarListing.objects.filter(
            status='active'
        ).prefetch_related('images').order_by('-created_at')[:6]

        featured_listing = CarListing.objects.filter(
            status='active'
        ).prefetch_related('images').order_by('-created_at').first()
    except Exception:
        latest_listings = []
        featured_listing = None

    return render(request, 'core/homepage.html', {
        'latest_listings': latest_listings,
        'featured_listing': featured_listing,
        'cities': YEMEN_CITIES,
    })