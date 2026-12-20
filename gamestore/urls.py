from django.contrib import admin
from django.urls import path, include
from .views import HomeView


urlpatterns = [
    path('', HomeView.as_view(), name="home"),

    path('admin/', admin.site.urls),

    path('api/cart/', include("cart.urls")),
    path('api/', include("account.urls")),
    path('api/', include("checkout.urls")),
    path('api/', include("store.urls")),
]
