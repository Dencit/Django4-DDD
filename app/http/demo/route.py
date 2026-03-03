from django.urls import path, re_path

from app.http.demo.ctrl import SampleCtrl

urlpatterns = [
    path('sample/save', SampleCtrl.save),
    re_path(r'^sample/update/(\d)$', SampleCtrl.update),
    re_path(r'^sample/delete/(\d)$', SampleCtrl.delete),
    re_path(r'^sample/read/(\d)$', SampleCtrl.read),
    re_path('sample/read', SampleCtrl.read),
    path('sample/index', SampleCtrl.index),
]
