from django.urls import path
from .import views

urlpatterns = [
    path('add-item/', views.add_item),
    path('item/<int:pk>/', views.item_detail),

]