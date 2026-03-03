from django.urls import path, include

urlpatterns = [
    # demo
    path('demo/', include('app.http.demo.route')),
]
