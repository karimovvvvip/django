from core.models import Category

def site_context(request):
    categories = Category.objects.filter(is_active=True)
    return {
        'site_categories': categories,
        'site_name': 'APKHub Premium',
    }