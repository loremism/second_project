from django.urls import path
from second_app import views

app_name = "second_app"
urlpatterns = [
    path('', views.IndexView.as_view(), name='list'),
    path('school_list', views.SchoolListView.as_view(), name='school_list'),
    path('create/', views.SchoolCreateView.as_view(), name='create'),
    path('update/<int:pk>/', views.SchoolUpdateView.as_view(), name='update'),
    path('<int:pk>/', views.SchoolDetailView.as_view(), name='detail'),
    path('<int:pk>/delete/', views.SchoolDeleteView.as_view(), name='delete'),
]
