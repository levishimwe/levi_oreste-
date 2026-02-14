from django.urls import path

from privacy import views

urlpatterns = [
    path("my-data/", views.MyDataView.as_view()),
    path("anonymize/", views.AnonymizeView.as_view()),
    path("consent-history/", views.ConsentHistoryView.as_view()),
]
