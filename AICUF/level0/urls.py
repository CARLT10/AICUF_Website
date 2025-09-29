from django.urls import path
from . import views


urlpatterns = [
    path('dashboard/',views.dashboard, name='dashboard'),
    path('aboutpage/',views.aboutpage, name='aboutpage'),
    path('contact/',views.contact, name='contact'),
    path('mood_feedback/', views.feedback_mood_view, name='feedback'),
    path('thank_you/', views.feedback_thankyou, name='feedback_thankyou'),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)